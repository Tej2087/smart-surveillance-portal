
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=200&text=AI%20SURVEILLANCE&fontSize=48&fontColor=00F7FF&stroke=FF00A8&animation=twinkling&color=0:080014,50:270A45,100:002B40&desc=INTELLIGENT%20THREAT%20DETECTION%20SYSTEM&descSize=13&descColor=FF4FD8&descAlignY=72" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=16&duration=2500&pause=1000&color=00F7FF&center=true&vCenter=true&width=500&lines=REAL-TIME+AI+SURVEILLANCE;EDGE+AI+%7C+COMPUTER+VISION;DETECT.+ANALYZE.+RESPOND." />

<br/>

![Python](https://img.shields.io/badge/Python-080B16?style=flat-square&logo=python&logoColor=00F7FF)
![YOLOv8](https://img.shields.io/badge/YOLOv8-080B16?style=flat-square&logoColor=FF00A8)
![OpenCV](https://img.shields.io/badge/OpenCV-080B16?style=flat-square&logo=opencv&logoColor=00F7FF)
![ESP32](https://img.shields.io/badge/ESP32-080B16?style=flat-square&logo=espressif&logoColor=FF00A8)
![Firebase](https://img.shields.io/badge/Firebase-080B16?style=flat-square&logo=firebase&logoColor=FFB800)

</div>

---

## Overview

An AI-powered smart surveillance system that transforms standard webcams into intelligent threat detection systems.

Combining computer vision, deep learning and embedded hardware, the system analyses live video feeds, detects potential threats, records incident evidence and activates physical alerts through an ESP32 microcontroller.

## Threat Detection Modules

| Module | Detection Engine |
|:---|:---|
| 🔥 Fire Detection | YOLOv8 + HSV Analysis |
| 🚨 Theft Detection | YOLOv8 + Zone-based State Machine |
| 🚗 Accident Detection | Custom YOLOv8 + Temporal Voting |

## System Architecture

```mermaid
flowchart TD
    A[WEBCAM] --> B[OPENCV]
    B --> C[YOLOv8 AI ENGINE]
    C --> D{THREAT DETECTED?}
    D -->|NO| B
    D -->|YES| E[INCIDENT RECORDING]
    D -->|YES| F[ESP32]
    F --> G[BUZZER / LED / RELAY]
    E --> H[CLOUDINARY]
    H --> I[FIREBASE]
    I --> J[WEB DASHBOARD]

    style A fill:#101020,stroke:#00F7FF,color:#fff
    style C fill:#21102F,stroke:#FF00A8,color:#fff
    style F fill:#102A28,stroke:#00FF9C,color:#fff
    style J fill:#101020,stroke:#00F7FF,color:#fff
```

## Key Features

- Real-time AI-based threat detection.
- Local video processing using OpenCV.
- Temporal voting and detection validation.
- Automated incident video recording.
- Pre-event frame buffering.
- Wireless ESP32 communication.
- Physical alerts through buzzer, LEDs and relay.
- Cloud-based evidence storage.
- Firebase-powered incident synchronization.

## Technology Stack

| Category | Technologies |
|:---|:---|
| Language | Python |
| AI / ML | YOLOv8, Ultralytics |
| Computer Vision | OpenCV, NumPy |
| Hardware | ESP32 |
| Communication | UDP Sockets |
| Cloud Storage | Cloudinary |
| Database | Firebase Realtime Database |
| Frontend | HTML, JavaScript, Tailwind CSS |

## Project Structure

```text
AI-SMART-SURVEILLANCE/
│
├── fire_detector.py
├── theft_detector.py
├── accident_detector.py
│
├── models/
├── hardware/
├── dashboard/
│
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/AI-SMART-SURVEILLANCE.git

cd AI-SMART-SURVEILLANCE

pip install opencv-python numpy ultralytics
pip install cloudinary firebase-admin
```

Configure model weights, Firebase credentials, Cloudinary credentials and ESP32 network settings before running the detection modules.

## Project Status

| Component | Status |
|:---|:---|
| Fire Detection | Implemented |
| Theft Detection | Implemented |
| Accident Detection | Implemented |
| ESP32 Integration | Implemented |
| Cloud Evidence Storage | Implemented |
| Firebase Synchronization | Implemented |

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=130&color=0:080014,50:270A45,100:002B40&text=SYSTEM%20ONLINE&fontSize=35&fontColor=00F7FF&animation=twinkling&desc=OBSERVE%20%E2%80%A2%20ANALYZE%20%E2%80%A2%20RESPOND&descColor=FF00A8&descSize=12&descAlignY=75" width="100%"/>

**THE FUTURE OF SURVEILLANCE IS INTELLIGENT.**

## Contributors

<div align="center">

**THE TEAM BEHIND THE SYSTEM**

| # | Contributor |
|:---:|:---|
| 01 | Tejendra Sesha Saroj Chevendra |
| 02 | Yindukuri Neeraj Shanmukh Sai |
| 03 | Vinjamuri Murali Krishna |
| 04 | Golla Jayavardhan |
| 05 | Kandukuri Albert |
| 06 | Neelisetty Naga Sai Bharat |

<br/>

<img src="https://img.shields.io/badge/TEAM_SIZE-06-00F7FF?style=for-the-badge&labelColor=080B16"/>
<img src="https://img.shields.io/badge/PROJECT-ENGINEERING_CLINICS-FF00A8?style=for-the-badge&labelColor=080B16"/>

</div>


</div>
