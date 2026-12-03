import cv2
import numpy as np
import os

# Create video folder
os.makedirs("data", exist_ok=True)

# Video settings
width = 640
height = 480
fps = 20
duration = 10

video = cv2.VideoWriter(
    "data/sample_drone_video.avi",
    cv2.VideoWriter_fourcc(*"XVID"),
    fps,
    (width, height)
)

for frame in range(fps * duration):

    # Create background
    image = np.zeros((height, width, 3), dtype=np.uint8)
    image[:] = (80, 120, 80)

    # Draw road
    cv2.rectangle(image, (0, 180), (640, 300), (70, 70, 70), -1)

    # Road markings
    cv2.line(image, (0, 240), (640, 240), (255, 255, 255), 2)

    # Draw buildings
    cv2.rectangle(image, (30, 30), (180, 150), (150, 150, 150), -1)
    cv2.rectangle(image, (450, 30), (600, 150), (150, 150, 150), -1)

    # Moving car
    car_x = 20 + frame * 4
    cv2.rectangle(image, (car_x, 200), (car_x + 70, 235), (255, 0, 0), -1)
    cv2.putText(image, "CAR", (car_x, 195),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Person near the building
    person_x = 300
    person_y = 120

    cv2.circle(image, (person_x, person_y), 10, (0, 0, 255), -1)
    cv2.line(image, (person_x, person_y + 10),
             (person_x, person_y + 45), (0, 0, 255), 4)

    # Frame information
    cv2.putText(image, f"DRONE CAMERA - FRAME {frame}",
                (10, 460), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 2)

    video.write(image)

video.release()

print("Sample drone video created successfully!")
print("Location: data/sample_drone_video.avi")