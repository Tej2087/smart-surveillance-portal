
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=220&text=AI%20SURVEILLANCE&fontSize=55&fontColor=00F7FF&stroke=FF00A8&animation=twinkling&color=0:080014,50:270A45,100:002B40&desc=INTELLIGENT%20THREAT%20DETECTION%20SYSTEM&descColor=FF4FD8&descSize=14" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=17&duration=2500&pause=800&color=00F7FF&center=true&vCenter=true&width=550&lines=REAL-TIME+AI+SURVEILLANCE;EDGE+AI+%2B+COMPUTER+VISION;DETECT.+ANALYZE.+RESPOND." />

<img src="https://img.shields.io/badge/AI-YOLOv8-FF00A8?style=for-the-badge"/>
<img src="https://img.shields.io/badge/VISION-OpenCV-00F7FF?style=for-the-badge"/>
<img src="https://img.shields.io/badge/HARDWARE-ESP32-9D4EDD?style=for-the-badge"/>
<img src="https://img.shields.io/badge/CLOUD-Firebase-FFB800?style=for-the-badge"/>

</div>

---

## Overview

An AI-powered smart surveillance system that transforms ordinary webcams into intelligent threat detection systems.

Using computer vision and deep learning, the system monitors live video feeds, identifies potential threats, captures incident evidence and triggers physical alerts through ESP32 hardware.

## Threat Detection

| MODULE | TECHNOLOGY |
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
    D -->|YES| E[INCIDENT RECORDING]
    D -->|YES| F[ESP32 ALERT]
    E --> G[CLOUDINARY]
    G --> H[FIREBASE]
    H --> I[WEB DASHBOARD]
    D -->|NO| B
```

## Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,cpp,opencv,pytorch,firebase,html,css,js,tailwind,git"/>

</div>

**Core:** Python · OpenCV · NumPy · YOLOv8

**Hardware:** ESP32 · UDP · Buzzer · LEDs · Relay

**Cloud:** Firebase Realtime Database · Cloudinary

**Frontend:** HTML · JavaScript · Tailwind CSS

## Key Features

- Real-time AI-powered threat detection.
- Edge-based video processing.
- Automated incident video recording.
- Pre-event frame buffering.
- Wireless ESP32 hardware alerts.
- Cloud-based evidence storage.
- Firebase-powered live incident dashboard.

## Project Structure

```text
AI-SURVEILLANCE/
├── fire_detector.py
├── theft_detector.py
├── accident_detector.py
├── models/
├── hardware/
├── dashboard/
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/AI-SURVEILLANCE.git

cd AI-SURVEILLANCE

pip install opencv-python numpy ultralytics
pip install cloudinary firebase-admin
```

Configure model weights, Firebase credentials, Cloudinary credentials and ESP32 network settings before execution.

## Development Status

| COMPONENT | STATUS |
|:---|:---:|
| Fire Detection | Complete |
| Theft Detection | Complete |
| Accident Detection | Complete |
| ESP32 Integration | Complete |
| Cloud Evidence Storage | Complete |
| Live Dashboard | Integrated |

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=150&color=0:080014,50:270A45,100:002B40&text=SYSTEM%20ONLINE&fontSize=38&fontColor=00F7FF&animation=twinkling&desc=OBSERVE%20%7C%20ANALYZE%20%7C%20RESPOND&descColor=FF00A8&descSize=13" width="100%"/>

**THE FUTURE OF SURVEILLANCE IS INTELLIGENT.**

</div>
