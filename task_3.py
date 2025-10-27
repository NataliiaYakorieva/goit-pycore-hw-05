import sys


def parse_log_line(line: str) -> dict | None:
    parts = line.strip().split()
    if len(parts) < 4:
        print("Logs don't have enough data to parce")
        return None

    date, time, level = parts[:3]
    description = " ".join(parts[3:])
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "description": description
    }


def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, encoding="utf-8") as file:
            for line in file:
                parsed = parse_log_line(line)
                if parsed:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except Exception as e:
        print(f"Error reading file: {e}")
    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log.get("level") == level.upper(), logs))


def count_logs_by_level(logs: list) -> dict:
    result = {}

    for log in logs:
        level = log.get("level")
        if level:
            result[level] = result.get(level, 0) + 1
    return result


def display_log_counts(counts: dict):
    # Print header
    print(f"\n{'Log level':<18} | {'Amount':<8}")
    print('-' * 19 + '|' + '-' * 8)

    # Print rows
    # Fixed order for consistent output, even if some levels are missing
    for level in ["INFO", "DEBUG", "ERROR", "WARNING"]:
        count = counts.get(level, 0)
        print(f"{level:<18} | {count:<8}")


def display_log_details(logs: list, log_level: str):
    print(f"\nLog details for level '{log_level}':")
    if not logs:
        print("No logs found for this level.")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['description']}")


def main():
    """
    Reads a log file and displays statistics for each log level:
    INFO, DEBUG, ERROR, WARNING.

    Optionally, if a log level is provided as a second argument,
    displays all log entries for that level.

    Usage: python main.py <logfile> [loglevel - optional]
    """

    if len(sys.argv) < 2:
        print("Usage: python main.py <logfile> [loglevel - optional]")
        return

    file_path = sys.argv[1]
    log_level = sys.argv[2].upper() if len(sys.argv) > 2 else None

    logs = load_logs(file_path)
    if not logs:
        print("No valid log entries found.")
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if log_level:
        filtered_logs = filter_logs_by_level(logs, log_level)
        display_log_details(filtered_logs, log_level)


if __name__ == "__main__":
    main()
