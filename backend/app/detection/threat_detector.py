
from collections import defaultdict

from backend.app.detection.log_processor import load_security_logs


def detect_threats(logs):
    """
    Detect suspicious activities using predefined security rules.
    """

    threats = []

    failed_login_attempts = defaultdict(int)

    # Rule 1: Detect repeated failed login attempts
    for log in logs:
        if log["event_type"].lower() == "failed login":

            key = (
                log["username"],
                log["source_ip"]
            )

            failed_login_attempts[key] += 1

    for (username, source_ip), count in failed_login_attempts.items():

        if count >= 3:
            threats.append({
                "threat_type": "Brute Force Attack",
                "username": username,
                "source_ip": source_ip,
                "severity": "HIGH",
                "description": (
                    f"{count} failed login attempts detected "
                    f"for user {username} from {source_ip}"
                )
            })

    # Rule 2: Detect privilege escalation
    for log in logs:

        if log["event_type"].lower() == "privilege escalation":
            threats.append({
                "threat_type": "Privilege Escalation",
                "username": log["username"],
                "source_ip": log["source_ip"],
                "severity": "CRITICAL",
                "description": log["description"]
            })

    # Rule 3: Detect suspicious login activity
    for log in logs:

        if log["event_type"].lower() == "suspicious login":
            threats.append({
                "threat_type": "Suspicious Login",
                "username": log["username"],
                "source_ip": log["source_ip"],
                "severity": "MEDIUM",
                "description": log["description"]
            })

    return threats


def run_threat_detection():

    print("\n=== CyberSentinel AI Threat Detection Engine ===")

    logs = load_security_logs()

    threats = detect_threats(logs)

    print("\nTotal Security Logs:", len(logs))
    print("Threats Detected:", len(threats))

    if threats:

        print("\nDetected Threats:")

        for index, threat in enumerate(threats, start=1):

            print(f"\nThreat #{index}")
            print("Type:", threat["threat_type"])
            print("Username:", threat["username"])
            print("Source IP:", threat["source_ip"])
            print("Severity:", threat["severity"])
            print("Description:", threat["description"])

    else:
        print("\nNo threats detected.")

    return threats


if __name__ == "__main__":
    run_threat_detection()
