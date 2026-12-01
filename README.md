# AI-Based Smart Surveillance System

An edge computer-vision surveillance system that turns a standard webcam into an automated hazard-detection and alerting node, paired with a live cloud web dashboard. Built with **OpenCV**, **YOLOv8**, **Cloudinary**, **Firebase Realtime Database**, and **Tailwind CSS**.

## Features

- **Fire Detection (`fire_detector.py`):** Combines a custom YOLOv8 model (`fire_model.pt`) with HSV color-ratio verification and multi-frame voting to reduce false alerts.
- **Theft / Hotbox Intrusion Detection (`theft_detector.py`):** Monitors protected regions (`hotboxes`) with `yolov8n.pt` using a `SAFE` -> `WARNING` -> `THEFT` state machine.
- **Traffic Accident Detection (`accident_detector.py`):** Uses `accident_model.pt` with confidence thresholding and temporal frame voting.
- **Pre-Event Evidence Buffering & Cloud Logging:** Captures pre-incident frames in a rolling buffer, saves `.webm` clips locally, uploads videos asynchronously to **Cloudinary**, and logs incident metadata to **Firebase Realtime Database**.
- **Live Command Center Dashboard (`index.html`):** Authenticated web portal displaying per-user alert counts, status badges, timestamps, and inline video playback.

## Repository Structure
## Setup & Usage

### 1. Python Detection Nodes
1. Install dependencies:
2. Copy `.env.example` to `.env` and fill in your Cloudinary and Firebase settings. Keep your Firebase Admin SDK JSON file locally as `serviceAccountKey.json` (ignored by Git).
3. Place your YOLO model weights (`fire_model.pt`, `accident_model.pt`, `yolov8n.pt`) in the project directory and run any detector:
### 2. Web Dashboard
Open `index.html` in a browser (or host via GitHub Pages / Firebase Hosting), register or sign in with Firebase Auth, and ensure `CAMERA_OWNER_UID` matches your authenticated user UID.
