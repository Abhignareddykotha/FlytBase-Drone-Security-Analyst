import os
import pandas as pd
from PIL import Image
from collections import Counter
from transformers import BlipProcessor, BlipForConditionalGeneration

print("\n===== AI FRAME DESCRIPTION SYSTEM =====")

# Load the BLIP image captioning model
print("Loading AI model...")

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

input_folder = "data/extracted_frames"

detection_file = "data/object_detections.csv"
telemetry_file = "data/telemetry.csv"

captions = []

# Load object detection results
if os.path.exists(detection_file):
    detections = pd.read_csv(detection_file)
else:
    detections = pd.DataFrame(
        columns=["frame", "object", "confidence"]
    )

# Load drone telemetry
if os.path.exists(telemetry_file):
    telemetry = pd.read_csv(telemetry_file)
else:
    telemetry = pd.DataFrame()

print("\nGenerating frame descriptions...\n")

# Process every extracted frame
for filename in sorted(os.listdir(input_folder)):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(input_folder, filename)

        image = Image.open(image_path).convert("RGB")

        # Generate a description using BLIP
        inputs = processor(
            image,
            return_tensors="pt"
        )

        output = model.generate(
            **inputs,
            max_new_tokens=50
        )

        blip_description = processor.decode(
            output[0],
            skip_special_tokens=True
        )

        # Find objects detected in this frame
        frame_objects = detections[
            detections["frame"] == filename
        ]

        object_counts = Counter(
            frame_objects["object"].dropna().tolist()
        )

        if object_counts:

            object_details = []

            for object_name, count in object_counts.items():
                object_details.append(
                    f"{count} {object_name}(s)"
                )

            detected_objects = ", ".join(object_details)

        else:
            detected_objects = "No target objects detected"

        # Find matching drone telemetry
        location = "Unknown"
        time = "Unknown"
        altitude = "Unknown"

        if not telemetry.empty:

            frame_info = telemetry[
                telemetry["frame"] == filename
            ]

            if not frame_info.empty:

                row = frame_info.iloc[0]

                location = row.get("location", "Unknown")
                time = row.get("time", "Unknown")
                altitude = row.get("altitude", "Unknown")

        # Build a complete frame description
        description = (
            f"Visual caption: {blip_description}. "
            f"Detected objects: {detected_objects}. "
            f"Drone location: {location}. "
            f"Time: {time}. "
            f"Altitude: {altitude}."
        )

        captions.append({
            "frame": filename,
            "description": description,
            "detected_objects": detected_objects,
            "location": location,
            "time": time,
            "altitude": altitude
        })

        print("\nFrame:", filename)
        print("Description:", description)

# Save all descriptions
df = pd.DataFrame(captions)

os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/frame_captions.csv",
    index=False
)

print("\n===== CAPTION GENERATION COMPLETED =====")
print("Total frames processed:", len(captions))
print("Descriptions saved to data/frame_captions.csv")