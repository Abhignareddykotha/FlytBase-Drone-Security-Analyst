import pandas as pd
import sqlite3
import os

# Create required folders
os.makedirs("data", exist_ok=True)
os.makedirs("logs", exist_ok=True)

print("\n===== DRONE SECURITY ANALYST =====")

# Connect to the database
conn = sqlite3.connect("data/drone_security.db")
cursor = conn.cursor()

# Rebuild the tables to avoid old records and duplicate alerts
cursor.execute("DROP TABLE IF EXISTS frames")
cursor.execute("DROP TABLE IF EXISTS security_alerts")

# Create frame index table
cursor.execute("""
CREATE TABLE frames (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    frame TEXT,
    time TEXT,
    location TEXT,
    altitude REAL,
    object TEXT,
    confidence REAL,
    description TEXT
)
""")

# Create security alerts table
cursor.execute("""
CREATE TABLE security_alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    frame TEXT,
    time TEXT,
    location TEXT,
    alert TEXT,
    priority TEXT
)
""")

conn.commit()

# Load detection and telemetry data
detection_file = "data/object_detections.csv"
telemetry_file = "data/telemetry.csv"
caption_file = "data/frame_captions.csv"

if not os.path.exists(detection_file):
    print("Object detection file not found. Run object_detection.py first.")
    conn.close()
    exit()

if not os.path.exists(telemetry_file):
    print("Telemetry file not found.")
    conn.close()
    exit()

detections = pd.read_csv(detection_file)
telemetry = pd.read_csv(telemetry_file)

# Combine detections with drone telemetry
data = pd.merge(detections, telemetry, on="frame", how="left")

# Add frame descriptions
if os.path.exists(caption_file):

    captions = pd.read_csv(caption_file)

    # Use only the frame name and description
    captions = captions[["frame", "description"]]

    data = pd.merge(data, captions, on="frame", how="left")

else:
    data["description"] = ""

# Fill missing information
data["time"] = data["time"].fillna("Unknown")
data["location"] = data["location"].fillna("Unknown")
data["altitude"] = data["altitude"].fillna(0)
data["description"] = data["description"].fillna(
    data["object"] + " detected"
)

print("\nProcessing detected frames...")

# Store every individual detection in the database
for _, row in data.iterrows():

    cursor.execute("""
    INSERT INTO frames
    (frame, time, location, altitude, object, confidence, description)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        row["frame"],
        row["time"],
        row["location"],
        row["altitude"],
        row["object"],
        row["confidence"],
        row["description"]
    ))

conn.commit()

print("Frame indexing completed!")

# Generate security alerts
print("\n===== SECURITY ANALYSIS =====")

for _, row in data.iterrows():

    obj = str(row["object"]).lower()
    confidence = float(row["confidence"])

    alert = ""
    priority = ""

    if obj == "person" and confidence >= 0.80:
        alert = "Person detected - Security review required"
        priority = "High"

    elif obj == "person" and confidence >= 0.50:
        alert = "Person detected - Review required"
        priority = "Medium"

    elif obj == "person":
        alert = "Possible person detection - Verify manually"
        priority = "Low"

    elif obj in ["car", "truck", "bus", "motorcycle"]:
        alert = "Vehicle detected - Monitor activity"
        priority = "Low"

    if alert:

        cursor.execute("""
        INSERT INTO security_alerts
        (frame, time, location, alert, priority)
        VALUES (?, ?, ?, ?, ?)
        """, (
            row["frame"],
            row["time"],
            row["location"],
            alert,
            priority
        ))

conn.commit()

# Read indexed frames
frames = pd.read_sql_query(
    "SELECT * FROM frames",
    conn
)

# Read security alerts
alerts = pd.read_sql_query(
    "SELECT * FROM security_alerts",
    conn
)

print("\n===== DATABASE SUMMARY =====")
print("Total detection records:", len(frames))
print("Unique frames:", frames["frame"].nunique())

print("\n===== OBJECT SUMMARY =====")
print(frames["object"].value_counts())

print("\n===== SECURITY SUMMARY =====")
print("Total alerts:", len(alerts))

if not alerts.empty:
    print(alerts["priority"].value_counts())

# Save CSV backups
frames.to_csv("data/frame_index.csv", index=False)
alerts.to_csv("logs/database_alerts.csv", index=False)

print("\nFrame index saved successfully!")
print("Security alerts saved successfully!")

# Search indexed frames
print("\n===== FRAME SEARCH =====")

search_term = input(
    "Enter an object, location or time to search: "
).strip()

query = """
SELECT * FROM frames
WHERE frame LIKE ?
OR time LIKE ?
OR location LIKE ?
OR object LIKE ?
OR description LIKE ?
"""

value = f"%{search_term}%"

results = pd.read_sql_query(
    query,
    conn,
    params=(value, value, value, value, value)
)

if not results.empty:
    print("\nMatching Frames:")
    print(results.to_string(index=False))
else:
    print("No matching frames found.")

conn.close()

print("\nDatabase connection closed.")
print("\n===== ANALYSIS COMPLETED =====")