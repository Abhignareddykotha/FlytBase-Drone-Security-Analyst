import cv2
import os

# Input video
video_path = "data/sample_drone_video.avi"

# Folder to save extracted frames
output_folder = "data/extracted_frames"
os.makedirs(output_folder, exist_ok=True)

# Open the video
video = cv2.VideoCapture(video_path)

if not video.isOpened():
    print("Error: Could not open video!")
    exit()

frame_count = 0

print("Extracting frames...")

while True:
    success, frame = video.read()

    if not success:
        break

    # Save every 10th frame
    if frame_count % 10 == 0:
        filename = os.path.join(
            output_folder,
            f"frame_{frame_count}.jpg"
        )

        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")

    frame_count += 1

video.release()

print("\nFrame extraction completed!")
print(f"Total video frames processed: {frame_count}")
print(f"Extracted images saved in: {output_folder}")