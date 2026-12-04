
from backend.app.database.connection import SessionLocal
from backend.app.detection.log_processor import load_security_logs
from backend.app.detection.threat_detector import detect_threats
from backend.app.services.incident_service import save_detected_threats


def run_detection():
    db = SessionLocal()

    try:
        print("\n=== CyberSentinel AI Automated Threat Detection ===")

        # Step 1: Load security logs
        logs = load_security_logs()
        print("Security logs loaded:", len(logs))

        # Step 2: Detect threats
        threats = detect_threats(logs)
        print("Threats detected:", len(threats))

        # Step 3: Save threats as MySQL incidents
        result = save_detected_threats(db, threats)

        print("\n=== Incident Storage Results ===")
        print("New incidents created:", result["created_count"])
        print("Duplicate incidents skipped:", result["skipped_count"])

        for incident in result["created_incidents"]:
            print(
                f"Incident ID: {incident.id} | "
                f"Threat: {incident.threat_category} | "
                f"Severity: {incident.severity}"
            )

        if result["skipped_incident_ids"]:
            print(
                "Skipped incident IDs:",
                result["skipped_incident_ids"]
            )

        print("\nThreat detection pipeline completed.")

    except Exception as error:
        print("Detection pipeline failed:", error)
        raise

    finally:
        db.close()


if __name__ == "__main__":
    run_detection()
