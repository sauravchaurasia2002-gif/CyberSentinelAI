
import json
from pathlib import Path


# Locate the sample security log dataset
PROJECT_ROOT = Path(__file__).resolve().parents[3]

LOG_FILE = (
    PROJECT_ROOT
    / "data"
    / "sample_logs"
    / "security_logs.json"
)


def load_security_logs():
    """Load security logs from the JSON file."""

    if not LOG_FILE.exists():
        raise FileNotFoundError(
            f"Security log file not found: {LOG_FILE}"
        )

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        logs = json.load(file)

    if not isinstance(logs, list):
        raise ValueError("Security logs must be a JSON list.")

    return logs


def validate_security_logs(logs):
    """Validate required fields in each security log."""

    required_fields = [
        "username",
        "event_type",
        "source_ip",
        "status",
        "description"
    ]

    valid_logs = []
    invalid_logs = []

    for index, log in enumerate(logs, start=1):

        if not isinstance(log, dict):
            invalid_logs.append({
                "record": index,
                "reason": "Record must be a JSON object"
            })
            continue

        missing_fields = [
            field for field in required_fields
            if field not in log or log[field] is None
        ]

        if missing_fields:
            invalid_logs.append({
                "record": index,
                "reason": f"Missing fields: {missing_fields}"
            })
            continue

        valid_logs.append(log)

    return valid_logs, invalid_logs


def get_event_summary(logs):
    """Count security events by event type."""

    summary = {}

    for log in logs:
        event_type = log["event_type"]

        summary[event_type] = (
            summary.get(event_type, 0) + 1
        )

    return summary


def process_security_logs():
    """Run the complete log processing pipeline."""

    print("\n=== CyberSentinel AI Log Processor ===")

    logs = load_security_logs()

    valid_logs, invalid_logs = validate_security_logs(logs)

    summary = get_event_summary(valid_logs)

    print("\nTotal records:", len(logs))
    print("Valid records:", len(valid_logs))
    print("Invalid records:", len(invalid_logs))

    print("\nEvent Summary:")

    for event_type, count in summary.items():
        print(f"{event_type}: {count}")

    if invalid_logs:
        print("\nInvalid Records:")

        for record in invalid_logs:
            print(record)

    return valid_logs


if __name__ == "__main__":
    process_security_logs()
