import unittest
from unittest.mock import patch
import io
from task_4 import main


class TestContactBotMain(unittest.TestCase):
    def run_main_with_inputs(self, inputs):
        # Patch input() to return values from the inputs list
        # Patch print() to capture output
        with patch('builtins.input', side_effect=inputs), \
                patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            try:
                main()
            except SystemExit:
                pass  # In case main() uses sys.exit()
            return mock_stdout.getvalue()

    def test_add_and_display_all(self):
        inputs = [
            "add Alice 12345",
            "add Bob 67890",
            "all",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Contact added.", output)
        self.assertIn("Alice: 12345", output)
        self.assertIn("Bob: 67890", output)
        self.assertIn("Good bye!", output)

    def test_invalid_add(self):
        inputs = [
            "add",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn(
            "Invalid arguments. Usage: add <name> <phone>",
            output)

    def test_change_and_phone(self):
        inputs = [
            "add Alice 12345",
            "change Alice 54321",
            "phone Alice",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Contact changed.", output)
        self.assertIn("54321", output)

    def test_phone_not_found(self):
        inputs = [
            "phone Bob",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Contact not found", output)

    def test_all_empty(self):
        inputs = [
            "all",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Your contact list is empty.", output)

    def test_invalid_command(self):
        inputs = [
            "foobar",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Invalid command.", output)

    def test_hello_and_exit(self):
        inputs = [
            "hello",
            "exit"
        ]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("How can I help you?", output)
        self.assertIn("Good bye!", output)

    def test_empty_string_and_exit(self):
        inputs = ["", "exit"]
        output = self.run_main_with_inputs(inputs)
        self.assertIn("Invalid command.", output)
        self.assertIn("Good bye!", output)


if __name__ == "__main__":
    unittest.main()
