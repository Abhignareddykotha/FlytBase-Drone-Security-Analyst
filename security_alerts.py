import pandas as pd
import os

# Read YOLO detection results
detections_file = "data/object_detections.csv"

# Read drone telemetry
telemetry_file = "data/telemetry.csv"

if not os.path.exists(detections_file):
    print("Object detection file not found.")
    exit()

if not os.path.exists(telemetry_file):
    print("Telemetry file not found.")
    exit()

detections_df = pd.read_csv(detections_file)
telemetry_df = pd.read_csv(telemetry_file)

# Combine detections with telemetry using frame name
df = pd.merge(detections_df, telemetry_df, on="frame", how="left")

alerts = []

print("\nStarting combined security analysis...\n")

for _, row in df.iterrows():

    object_name = row["object"]
    confidence = float(row["confidence"])

    alert = None
    priority = None

    if object_name == "person" and confidence >= 0.60:
        alert = "Person detected - Review required"
        priority = "Medium"

    elif object_name in ["car", "truck", "bus", "motorcycle"]:
        alert = "Vehicle detected"
        priority = "Low"

    if alert:

        alerts.append({
            "frame": row["frame"],
            "time": row["time"],
            "location": row["location"],
            "altitude": row["altitude"],
            "detected_object": object_name,
            "confidence": confidence,
            "alert": alert,
            "priority": priority
        })

        print(
            f"{priority} ALERT: {object_name} detected "
            f"at {row['location']} | Time: {row['time']}"
        )

# Save alerts
os.makedirs("logs", exist_ok=True)

alerts_df = pd.DataFrame(alerts)

alerts_df.to_csv("logs/security_alerts.csv", index=False)

print("\n===== SECURITY ANALYSIS COMPLETED =====")
print("Total alerts generated:", len(alerts))
print("Results saved to logs/security_alerts.csv")