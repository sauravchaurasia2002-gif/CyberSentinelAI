
from backend.app.services.ml_detection_service import (
    predict_security_event,
    check_ml_service_health
)


print("\nChecking ML service health...")
health = check_ml_service_health()
print(health)

if health.get("status") != "healthy":
    raise RuntimeError("ML service is not healthy.")

print("\nTesting suspicious security event...")

test_event = {
    "event_type": 2,
    "status": 2,
    "ip_is_private": 1,
    "failed_login_count_10m": 3
}

result = predict_security_event(test_event)

print("\nML Prediction Result:")
print(result)

if not result.get("success"):
    raise RuntimeError("ML prediction was unsuccessful.")

print("\nWindows backend to Ubuntu ML integration successful!")
