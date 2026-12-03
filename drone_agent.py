import pandas as pd
import os

print("\n===== DRONE SECURITY ANALYST =====")

# Load the input files
detection_file = "data/object_detections.csv"
telemetry_file = "data/telemetry.csv"

if not os.path.exists(detection_file):
    print("Object detection file not found.")
    exit()

if not os.path.exists(telemetry_file):
    print("Telemetry file not found.")
    exit()

detections = pd.read_csv(detection_file)
telemetry = pd.read_csv(telemetry_file)

print("\nLoading detection results...")
print("Loading drone telemetry...")

# Combine detection details with drone information
report = pd.merge(detections, telemetry, on="frame", how="left")

alerts = []

# Check each detected object
for _, row in report.iterrows():

    obj = str(row["object"]).lower()
    confidence = float(row["confidence"])

    alert = "Object detected"
    priority = "Low"

    if obj == "person":

        if confidence >= 0.80:
            alert = "Person detected - Security review required"
            priority = "High"

        elif confidence >= 0.50:
            alert = "Person detected - Review required"
            priority = "Medium"

        else:
            alert = "Possible person detection - Verify manually"
            priority = "Low"

    elif obj in ["car", "truck", "bus", "motorcycle"]:
        alert = "Vehicle detected - Monitor activity"
        priority = "Low"

    # Add the result to the alert list
    alerts.append({
        "frame": row["frame"],
        "object": obj,
        "confidence": confidence,
        "time": row.get("time", "Unknown"),
        "location": row.get("location", "Unknown"),
        "altitude": row.get("altitude", "Unknown"),
        "alert": alert,
        "priority": priority
    })

# Save the final security report
os.makedirs("logs", exist_ok=True)

final_report = pd.DataFrame(alerts)

final_report.to_csv(
    "logs/drone_security_report.csv",
    index=False
)

# Save only medium and high priority alerts
security_alerts = final_report[
    final_report["priority"].isin(["High", "Medium"])
]

security_alerts.to_csv(
    "logs/security_alerts.csv",
    index=False
)

# Display the results
print("\n===== SECURITY ANALYSIS REPORT =====")

if not final_report.empty:
    print(final_report.to_string(index=False))
else:
    print("No objects detected.")

print("\n===== SECURITY SUMMARY =====")
print("Total detections:", len(final_report))
print("High priority:", len(final_report[final_report["priority"] == "High"]))
print("Medium priority:", len(final_report[final_report["priority"] == "Medium"]))
print("Low priority:", len(final_report[final_report["priority"] == "Low"]))

print("\nSecurity reports saved successfully!")
print("\n===== ANALYSIS COMPLETED =====")