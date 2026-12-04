
<div align="center">

# NETWATCH
### EDGE AI THREAT DETECTION + CLOUD TELEMETRY

<img src="https://img.shields.io/badge/SYSTEM-EDGE_AUTONOMOUS-00F7FF?style=for-the-badge&labelColor=080B12"/>
<img src="https://img.shields.io/badge/STATUS-ACTIVE-00FF9C?style=for-the-badge&labelColor=080B12"/>
<img src="https://img.shields.io/badge/AI-YOLOv8-FF00A8?style=for-the-badge&labelColor=080B12"/>

<br/>

**Transforming ordinary cameras into intelligent, real-time threat detection systems.**

[Overview](#overview) • [Architecture](#system-architecture) • [Threat Modules](#threat-detection-modules) • [Tech Stack](#technology-stack) • [Installation](#installation)

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:090014,50:3B0A55,100:007F91&height=3&section=header" width="100%"/>

</div>

## Overview

**NETWATCH** is an AI-powered smart surveillance platform designed to transform conventional webcam feeds into intelligent monitoring systems.

Instead of simply recording footage, NETWATCH analyses live video streams locally using computer vision and deep learning models to identify potentially dangerous events.

When a threat is detected, the system captures incident footage, communicates with embedded hardware, triggers physical alerts, and synchronizes incident data with a cloud-backed monitoring dashboard.

The system combines edge AI processing, embedded hardware integration, and cloud telemetry into a unified surveillance pipeline.

### Core Capabilities

| Capability | Description |
|---|---|
| 🔥 Fire Detection | YOLOv8 detection combined with HSV flame analysis |
| 🚨 Theft Detection | Zone-based monitoring and state-machine logic |
| 🚗 Accident Detection | Sliding-window detection with confidence voting |
| 🎥 Evidence Capture | Pre-event buffering and incident video recording |
| ☁️ Cloud Storage | Asynchronous evidence uploads through Cloudinary |
| 📡 Hardware Alerts | Wireless ESP32 communication and physical alerts |
| 🖥️ Live Dashboard | Firebase-backed incident monitoring and playback |

---

## System Architecture

NETWATCH follows an edge-first architecture where computationally intensive AI inference happens locally, while cloud services handle incident storage and dashboard synchronization.

```mermaid
flowchart TD
    A[WEBCAM / VIDEO INPUT] --> B[OPENCV FRAME CAPTURE]
    B --> C[YOLOv8 INFERENCE]
    C --> D{THREAT DETECTED?}
    D -->|NO| B
    D -->|YES| E[THREAT DECISION ENGINE]
    E --> F[INCIDENT VIDEO CAPTURE]
    E --> G[ESP32 UDP SIGNAL]
    G --> H[BUZZER / LED / RELAY]
    F --> I[CLOUDINARY UPLOAD]
    I --> J[FIREBASE REALTIME DATABASE]
    J --> K[NETWATCH WEB DASHBOARD]
```

### Processing Pipeline

1. **Video Acquisition** – Webcam frames are continuously captured through OpenCV.
2. **Edge Intelligence** – YOLOv8 models analyse frames for configured threat categories.
3. **Threat Validation** – Detection confidence, visual filtering and temporal voting validate events.
4. **Evidence Preservation** – Relevant footage is buffered and recorded locally.
5. **Hardware Response** – UDP messages communicate threat states to the ESP32.
6. **Cloud Synchronization** – Incident videos are uploaded asynchronously to Cloudinary.
7. **Live Monitoring** – Firebase Realtime Database synchronizes incident information with the web dashboard.

---

## Threat Detection Modules

NETWATCH currently contains three primary detection modules.

### NODE_01 — FIRE DETECTION

**Engine:** `fire_model.pt` + HSV Analysis

A hybrid detection pipeline combining YOLOv8 inference with HSV-based flame pixel analysis.

**Detection Logic**
- YOLOv8 identifies potential fire events.
- HSV filtering checks for flame-like colour characteristics.
- A sliding voting window validates detections across multiple frames.
- An alarm is triggered when at least 15 out of 30 frames vote positive.

**Evidence Handling**
- Maintains a rolling pre-event frame buffer.
- Captures incident footage in `.webm` format.
- Uploads recorded evidence to Cloudinary.
- Registers the incident in Firebase.

### NODE_02 — THEFT DETECTION

**Engine:** `yolov8n.pt` + Hotbox State Machine

A zone-based surveillance module designed to monitor object movement and suspicious activity within configured target regions.

**Detection Logic**

The system uses spatial intersection checks and a state machine:

| State | Meaning |
|---|---|
| SAFE | No suspicious activity |
| WARNING | Potential intrusion detected |
| THEFT | Suspicious object removal condition met |

**Evidence Handling**
- Monitors configured surveillance zones.
- Tracks objects and their relationship with monitored regions.
- Records incident footage when theft conditions are satisfied.
- Uploads evidence and creates a Firebase incident entry.

### NODE_03 — ACCIDENT DETECTION

**Engine:** `accident_model.pt`

A dedicated detection module designed to identify traffic accident events through video-frame analysis.

**Detection Logic**
- YOLOv8-based accident classification.
- Confidence threshold of 0.30.
- Sliding-window voting across 30 frames.
- At least 10 positive votes required to activate an alert.

**Evidence Handling**
- Maintains a rolling frame buffer.
- Records incident footage.
- Transmits an accident alert to the ESP32.
- Synchronizes incident information with Firebase.

---

## Hardware Integration

NETWATCH extends software-based detection into the physical environment through ESP32 microcontroller integration.

| Component | Function |
|---|---|
| ESP32 | Receives wireless threat signals |
| Buzzer | Audible emergency notification |
| LEDs | Visual alert indication |
| Relay Module | Switching of compatible external circuits |
| Webcam | Live video acquisition |
| Computer | Local AI inference and processing |
| Breadboard | Hardware prototyping and connections |

### Communication Protocol

The computer communicates with the ESP32 through UDP socket communication.

The detection modules use state-based messages:

| Signal | Meaning |
|---|---|
| `S` | SAFE |
| `F` | FIRE |
| `A` | ACCIDENT |

The theft module also uses the configured alarm-state signalling mechanism.

The ESP32 interprets incoming signals and controls the connected output devices according to its firmware.

---

## Cloud Telemetry

NETWATCH uses cloud services to preserve incident evidence and synchronize monitoring information.

### Cloudinary
- Stores recorded incident videos.
- Provides remotely accessible evidence URLs.
- Supports asynchronous uploads to avoid blocking the detection pipeline.

### Firebase Realtime Database
- Stores incident records.
- Maintains event timestamps and incident categories.
- Stores evidence URLs and incident resolution status.
- Supports dashboard synchronization.

### Incident Record Structure

```json
{
  "type": "FIRE",
  "timestamp": "YYYY-MM-DD HH:MM:SS",
  "media_url": "CLOUD_VIDEO_URL",
  "status": "UNRESOLVED",
  "owner_uid": "CAMERA_OWNER_UID"
}
```

---

## Web Dashboard

The NETWATCH monitoring interface provides a centralized view of surveillance activity.

**Dashboard capabilities include:**

- Firebase Authentication.
- User-specific incident feeds.
- Real-time incident updates.
- Incident classification and status.
- Cloud-hosted `.webm` evidence playback.

**Frontend:** HTML · Tailwind CSS · JavaScript

---

## Technology Stack

<div align="center">

| Layer | Technologies |
|---|---|
| Core | Python 3.10+ |
| Computer Vision | OpenCV · NumPy |
| AI / Deep Learning | YOLOv8 · Ultralytics |
| Embedded Hardware | ESP32 · UDP |
| Cloud Storage | Cloudinary |
| Database | Firebase Realtime Database |
| Authentication | Firebase Auth |
| Frontend | HTML · Tailwind CSS · JavaScript |
| Video Processing | OpenCV VideoWriter |

</div>

---

## Project Structure

```text
NETWATCH/
│
├── fire_detector.py
├── theft_detector.py
├── accident_detector.py
│
├── models/
│   ├── fire_model.pt
│   ├── accident_model.pt
│   └── yolov8n.pt
│
├── hardware/
│   └── esp32_firmware.ino
│
├── dashboard/
│   ├── index.html
│   └── assets/
│
├── fire_evidence/
├── captured_faces/
├── accident_evidence/
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Directory names may be adjusted to match the actual repository.*

---

## Installation

### Prerequisites

- Python 3.10+
- Webcam or compatible video input
- ESP32 development board
- Required trained YOLOv8 model weights
- Firebase project and service account credentials
- Cloudinary account

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/NETWATCH.git

cd NETWATCH
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install opencv-python numpy ultralytics
pip install cloudinary firebase-admin
```

### 4. Configure Credentials

Configure the following before launching the system:

- Cloudinary cloud name and API credentials.
- Firebase Realtime Database URL.
- Firebase service account credentials.
- ESP32 IP address and UDP port.
- Model weight paths.
- Webcam device index.

Keep credentials in environment variables or a local configuration file. Never commit private keys or service account JSON files.

### 5. Launch Detection Modules

```bash
python fire_detector.py
```

```bash
python theft_detector.py
```

```bash
python accident_detector.py
```

Run the ESP32 firmware separately after configuring the hardware and network connection.

---

## Security & Reliability

- AI inference is performed locally to reduce dependence on continuous cloud processing.
- Cloud uploads run asynchronously.
- Firebase access should be restricted using appropriate authentication and database security rules.
- Private credentials must remain outside version control.
- Relay connections must be electrically verified before connecting external loads.
- Detection thresholds should be validated using controlled test scenarios.

---

## Development Roadmap

| Feature | Status |
|---|---|
| Webcam-based monitoring | Implemented |
| YOLOv8 threat detection | Implemented |
| Fire detection | Implemented |
| Theft detection | Implemented |
| Accident detection | Implemented |
| Incident video recording | Implemented |
| Cloudinary evidence storage | Implemented |
| Firebase incident synchronization | Implemented |
| ESP32 hardware integration | Implemented |
| Mobile push notifications | Planned |
| LCD alert display | Planned |
| Advanced fall detection | Planned |
| Expanded threat classification | Planned |

*Implementation status describes the documented project modules; end-to-end performance and reliability require testing.*

---

## Future Scope

NETWATCH is designed around a modular architecture that can be extended with additional detection models and hardware capabilities.

Potential enhancements include:

- Mobile notifications for remote incident awareness.
- Expanded suspicious-activity recognition.
- Fall detection and medical emergency identification.
- Improved incident analytics and historical reporting.
- Additional sensor integration.
- Multi-camera monitoring and centralized management.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:090014,50:3B0A55,100:007F91&height=3&section=footer" width="100%"/>

### NETWATCH // INTELLIGENT SURVEILLANCE

**SEE THE THREAT. DETECT THE EVENT. TRIGGER THE RESPONSE.**

`EDGE INTELLIGENCE` &nbsp; `REAL-TIME DETECTION` &nbsp; `CLOUD TELEMETRY`

</div>
