import pandas as pd
import os

print("\n===== DRONE ACTIVITY CONTEXT SUMMARY =====")

# File locations
report_file = "logs/drone_security_report.csv"
caption_file = "data/frame_captions.csv"

# Check whether the security report exists
if not os.path.exists(report_file):

    print("Security report not found. Run drone_agent.py first.")
    exit()

# Read the latest detection report
data = pd.read_csv(report_file)

# Add frame descriptions if available
if os.path.exists(caption_file):

    captions = pd.read_csv(caption_file)

    if "description" in captions.columns:

        data = pd.merge(
            data,
            captions[["frame", "description"]],
            on="frame",
            how="left"
        )

else:
    data["description"] = "Description not available"

# Handle missing values
data = data.fillna("Unknown")

if data.empty:

    print("No detection records found.")

else:

    # Overall detection information
    total_detections = len(data)
    unique_frames = data["frame"].nunique()

    print("\nTotal detections:", total_detections)
    print("Unique frames:", unique_frames)

    print("\n===== ACTIVITY BY LOCATION =====")

    for location, group in data.groupby("location"):

        print("\nLocation:", location)

        object_counts = group["object"].value_counts()

        for object_name, count in object_counts.items():

            print(
                object_name,
                "detected",
                count,
                "time(s)"
            )

    print("\n===== OVERALL ACTIVITY SUMMARY =====")

    print(data["object"].value_counts())

    # Create a text summary
    os.makedirs("logs", exist_ok=True)

    with open(
        "logs/context_summary.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("DRONE SECURITY ACTIVITY SUMMARY\n\n")

        file.write(
            "Total detections: " +
            str(total_detections) + "\n"
        )

        file.write(
            "Unique frames: " +
            str(unique_frames) + "\n\n"
        )

        for location, group in data.groupby("location"):

            file.write("\nLocation: " + str(location) + "\n")

            for object_name, count in group["object"].value_counts().items():

                file.write(
                    str(object_name) +
                    " detected " +
                    str(count) +
                    " time(s)\n"
                )

        file.write("\n===== FRAME DETAILS =====\n")

        for _, row in data.iterrows():

            file.write("\nFrame: " + str(row["frame"]) + "\n")
            file.write("Object: " + str(row["object"]) + "\n")
            file.write("Time: " + str(row["time"]) + "\n")
            file.write("Location: " + str(row["location"]) + "\n")
            file.write("Description: " + str(row["description"]) + "\n")

    print("\nContext summary saved successfully!")
    print("File: logs/context_summary.txt")