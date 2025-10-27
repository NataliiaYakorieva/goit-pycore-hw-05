import tempfile
import os
from io import StringIO
import sys
import unittest
from unittest.mock import patch

from task_3 import main


class TestMainIntegration(unittest.TestCase):
    def setUp(self):
        self.log_lines = [
            "2024-01-22 08:30:01 INFO User logged in successfully.",
            "2024-01-22 08:45:23 DEBUG Attempting to connect to the database.",
            "2024-01-22 09:00:45 ERROR Database connection failed.",
            "2024-01-22 09:15:10 INFO Data export completed.",
            "2024-01-22 10:30:55 WARNING Disk usage above 80%.",
            "2024-01-22 11:05:00 DEBUG Starting data backup process.",
            "2024-01-22 11:30:15 ERROR Backup process failed.",
            "2024-01-22 12:00:00 INFO User logged out.",
            "2024-01-22 12:45:05 DEBUG Checking system health.",
            "2024-01-22 13:30:30 INFO Scheduled maintenance."
        ]
        self.temp_file = tempfile.NamedTemporaryFile(
            delete=False, mode='w', encoding='utf-8')
        self.temp_file.write('\n'.join(self.log_lines))
        self.temp_file.close()
        self.file_path = self.temp_file.name

    def tearDown(self):
        os.remove(self.file_path)

    def test_main_no_args(self):
        test_argv = ['main.py']
        with patch.object(sys, 'argv', test_argv):
            with patch('sys.stdout', new_callable=StringIO) as captured_output:
                main()
                output = captured_output.getvalue()
        self.assertIn(
            "Usage: python main.py <logfile> [loglevel - optional]",
            output)

    def test_main_valid_file(self):
        test_argv = ['main.py', self.file_path]
        with patch.object(sys, 'argv', test_argv):
            with patch('sys.stdout', new_callable=StringIO) as captured_output:
                main()
                output = captured_output.getvalue()
        self.assertIn("Log level", output)
        self.assertIn("INFO", output)
        self.assertIn("DEBUG", output)
        self.assertIn("ERROR", output)
        self.assertIn("WARNING", output)
        self.assertIn("4", output)  # INFO count
        self.assertIn("3", output)  # DEBUG count
        self.assertIn("2", output)  # ERROR count
        self.assertIn("1", output)  # WARNING count

    def test_main_valid_file_and_level(self):
        test_argv = ['main.py', self.file_path, 'error']
        with patch.object(sys, 'argv', test_argv):
            with patch('sys.stdout', new_callable=StringIO) as captured_output:
                main()
                output = captured_output.getvalue()
        self.assertIn("Log details for level 'ERROR':", output)
        self.assertIn(
            "2024-01-22 09:00:45 - Database connection failed.",
            output)
        self.assertIn("2024-01-22 11:30:15 - Backup process failed.", output)

    def test_main_file_not_found(self):
        test_argv = ['main.py', 'nonexistent.log']
        with patch.object(sys, 'argv', test_argv):
            with patch('sys.stdout', new_callable=StringIO) as captured_output:
                main()
                output = captured_output.getvalue()
        self.assertIn("File not found: nonexistent.log", output)
        self.assertIn("No valid log entries found.", output)

    def test_main_empty_file(self):
        empty_file = tempfile.NamedTemporaryFile(
            delete=False, mode='w', encoding='utf-8')
        empty_file.close()
        test_argv = ['main.py', empty_file.name]
        with patch.object(sys, 'argv', test_argv):
            with patch('sys.stdout', new_callable=StringIO) as captured_output:
                main()
                output = captured_output.getvalue()
        os.remove(empty_file.name)
        self.assertIn("No valid log entries found.", output)


if __name__ == "__main__":
    unittest.main()
