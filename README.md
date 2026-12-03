# FlytBase Drone Security Analyst

An AI-powered drone security monitoring and analysis prototype that uses computer vision, image captioning, telemetry data, and automated security rules to analyse simulated drone footage.

## Project Overview

This project demonstrates a prototype of a docked drone monitoring a fixed property. It processes simulated video frames and drone telemetry to identify objects, generate frame descriptions, maintain event context, and produce security alerts.

## Features

- **Object Detection:** Uses pretrained YOLOv8 to detect people and vehicles.
- **Image Captioning:** Uses the BLIP vision-language model to generate descriptions of image frames.
- **Telemetry Integration:** Combines frame information with location, timestamp, and altitude.
- **Security Alerts:** Classifies detections into High, Medium, and Low priority using confidence-based rules.
- **Frame Indexing:** Stores detection records, descriptions, and telemetry in an SQLite database.
- **Event Search:** Supports keyword-based searches by object, location, priority, and time.
- **Context Summary:** Generates summaries of detected activities.
- **Interactive Dashboard:** Provides visual summaries, detection records, alerts, and an agent-style question interface.

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- BLIP (Hugging Face Transformers)
- OpenCV
- Pandas
- NumPy
- SQLite
- Streamlit

## Project Structure

```text
FlytBase-Drone-Security-Analyst/
│
├── data/
├── docs/
├── logs/
├── app.py
├── check_database.py
├── context_summary.py
├── create_video.py
├── drone_agent.py
├── extract_frames.py
├── frame_captions.py
├── main.py
├── object_detection.py
├── search_events.py
├── security_alerts.py
└── requirements.txt
```

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/Abhignareddykotha/FlytBase-Drone-Security-Analyst.git
```

2. Navigate to the project folder:

```bash
cd FlytBase-Drone-Security-Analyst
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit dashboard:

```bash
streamlit run app.py
```

## Current Prototype Scope

The current implementation uses simulated video frames and telemetry data. Object detection and image captioning use pretrained models. Security priority levels are assigned through confidence-based rules, while event search and the dashboard question interface use rule-based logic.

This is a prototype and does not currently provide live drone streaming or fully autonomous threat detection.

## Future Improvements

- Integrate live drone video and telemetry.
- Improve detection performance across different environments.
- Add semantic search and a full language-model-based agent.
- Improve activity recognition and alert reasoning.
- Expand testing with more diverse video scenarios.

- ## Demo Video

[View Project Demonstration on Google Drive](https://drive.google.com/drive/folders/1SuAiX4IVyudBep7HDdwPYOejk59_Zrw0?usp=sharing)

## Author

Abhigna Reddy
