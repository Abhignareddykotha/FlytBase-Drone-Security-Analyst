from ultralytics import YOLO
import cv2
import os
import pandas as pd

# Load the pre-trained YOLO model
print("Loading YOLO model...")
model = YOLO("yolov8n.pt")

# Input and output folders
input_folder = "data/extracted_frames"
output_folder = "data/detected_frames"

os.makedirs(output_folder, exist_ok=True)

# Classes we want to identify
wanted_objects = ["person", "car", "truck", "bus", "motorcycle"]

detections = []

print("\nStarting object detection...\n")

# Read all extracted images
for filename in sorted(os.listdir(input_folder)):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(input_folder, filename)

        # Run YOLO detection
        results = model(image_path)

        for result in results:

            # Draw detection boxes
            annotated_image = result.plot()

            # Save the annotated image
            output_path = os.path.join(output_folder, filename)
            cv2.imwrite(output_path, annotated_image)

            # Store detected objects
            for box in result.boxes:

                class_id = int(box.cls[0])
                object_name = model.names[class_id]
                confidence = float(box.conf[0])

                if object_name in wanted_objects:

                    detections.append({
                        "frame": filename,
                        "object": object_name,
                        "confidence": round(confidence, 3)
                    })

                    print(
                        f"{filename}: {object_name} "
                        f"(Confidence: {confidence:.2f})"
                    )

# Save detection results
df = pd.DataFrame(detections)

df.to_csv("data/object_detections.csv", index=False)

print("\n===== DETECTION COMPLETED =====")
print("Results saved to data/object_detections.csv")
print("Annotated images saved to data/detected_frames")

if not detections:
    print("No target objects detected in these frames.")