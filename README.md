
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=280&text=AI%20SURVEILLANCE&fontSize=58&fontColor=00F7FF&stroke=FF00A8&strokeWidth=2&animation=twinkling&color=0:050510,40:160A32,100:001C2B&desc=INTELLIGENT%20THREAT%20DETECTION%20SYSTEM&descSize=16&descColor=FF4FD8&descAlignY=72" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2500&pause=800&color=00F7FF&center=true&vCenter=true&width=650&lines=INITIALIZING+SURVEILLANCE+SYSTEM...;AI+THREAT+DETECTION+%7C+EDGE+COMPUTING;REAL-TIME+VISION+%7C+ESP32+INTEGRATION;MONITORING+THE+WORLD%2C+ONE+FRAME+AT+A+TIME." />

<br/>

<img src="https://img.shields.io/badge/AI%20ENGINE-YOLOv8-FF00A8?style=for-the-badge&labelColor=080B16"/>
<img src="https://img.shields.io/badge/VISION-OpenCV-00F7FF?style=for-the-badge&labelColor=080B16"/>
<img src="https://img.shields.io/badge/HARDWARE-ESP32-9D4EDD?style=for-the-badge&labelColor=080B16"/>
<img src="https://img.shields.io/badge/CLOUD-FIREBASE-FFB800?style=for-the-badge&labelColor=080B16"/>

<br/><br/>

**NOT JUST SURVEILLANCE. INTELLIGENCE IN EVERY FRAME.**

</div>

---

## SYSTEM OVERVIEW

> [!IMPORTANT]
> **AI-BASED SMART SURVEILLANCE SYSTEM WITH ESP32 HARDWARE INTEGRATION**

Traditional surveillance systems depend heavily on human observation. This project introduces an intelligent monitoring approach that combines computer vision, deep learning and embedded hardware to detect potentially dangerous events and initiate automated responses.

A standard webcam becomes an intelligent surveillance input, continuously analysed by AI models running locally.

When a configured threat is detected, the system can preserve incident footage, communicate with an ESP32 microcontroller and activate physical alert mechanisms. Incident information and evidence are synchronized with cloud services for centralized monitoring.

### SYSTEM CAPABILITIES

| MODULE | FUNCTION | TECHNOLOGY |
|:---|:---|:---|
| 🔥 FIRE DETECTION | Fire identification | YOLOv8 + HSV |
| 🚨 THEFT DETECTION | Zone-based suspicious activity | YOLOv8 + State Machine |
| 🚗 ACCIDENT DETECTION | Accident identification | Custom YOLOv8 Model |
| 🎥 EVIDENCE CAPTURE | Incident video recording | OpenCV |
| 📡 HARDWARE RESPONSE | Physical emergency alerts | ESP32 |
| ☁️ CLOUD TELEMETRY | Evidence and event synchronization | Cloudinary + Firebase |

---

## LIVE SYSTEM ARCHITECTURE

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=15&duration=1800&pause=500&color=00F7FF&center=true&vCenter=true&width=550&lines=VIDEO+INPUT+%3E+AI+INFERENCE;AI+INFERENCE+%3E+THREAT+VALIDATION;THREAT+VALIDATION+%3E+RESPONSE;RESPONSE+%3E+CLOUD+SYNCHRONIZATION" />

</div>

```mermaid
flowchart TD
    A["WEBCAM INPUT"] --> B["OPENCV FRAME CAPTURE"]
    B --> C["YOLOv8 AI INFERENCE"]
    C --> D{"THREAT DETECTED?"}

    D -->|NO| B
    D -->|YES| E["THREAT VALIDATION"]

    E --> F["INCIDENT VIDEO RECORDING"]
    E --> G["ESP32 UDP COMMUNICATION"]

    G --> H["BUZZER + LED + RELAY"]

    F --> I["CLOUDINARY STORAGE"]
    I --> J["FIREBASE REALTIME DATABASE"]

    J --> K["WEB MONITORING DASHBOARD"]

    style A fill:#101020,stroke:#00F7FF,color:#00F7FF
    style C fill:#21102F,stroke:#FF00A8,color:#FFFFFF
    style E fill:#21102F,stroke:#FF00A8,color:#FFFFFF
    style H fill:#102A28,stroke:#00FF9C,color:#FFFFFF
    style K fill:#101020,stroke:#00F7FF,color:#FFFFFF
```

### PROCESSING PIPELINE

**01 — VIDEO ACQUISITION**

Webcam streams are captured using OpenCV and continuously supplied to the AI detection pipeline.

**02 — INTELLIGENT ANALYSIS**

YOLOv8 models analyse incoming frames and identify configured threat categories.

**03 — THREAT VALIDATION**

Confidence thresholds, HSV filtering and temporal voting logic help validate detections.

**04 — AUTOMATED RESPONSE**

The system communicates with the ESP32 through UDP signals to initiate physical alerts.

**05 — EVIDENCE PRESERVATION**

Incident footage is recorded locally and uploaded asynchronously to Cloudinary.

**06 — CLOUD SYNCHRONIZATION**

Firebase Realtime Database stores incident information for dashboard access.

---

## THREAT DETECTION MODULES

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=20&duration=2200&pause=1000&color=FF00A8&center=true&vCenter=true&width=450&lines=THREAT+CLASSIFICATION+ENGINE;THREE+INTELLIGENT+DETECTION+NODES;CONTINUOUS+VIDEO+ANALYSIS" />

</div>

### NODE 01 | FIRE DETECTION

`fire_detector.py`

**Detection Engine:** `fire_model.pt` + HSV Analysis

A hybrid detection mechanism designed to identify potential fire events.

- YOLOv8-based fire detection.
- HSV colour-space flame verification.
- 30-frame temporal voting window.
- Minimum 15 positive votes for alarm activation.
- Rolling pre-event frame buffering.
- Automatic incident video recording.
- Cloud evidence synchronization.

### NODE 02 | THEFT DETECTION

`theft_detector.py`

**Detection Engine:** `yolov8n.pt` + Hotbox State Machine

A spatial monitoring system that analyses object interactions within predefined surveillance zones.

**STATE TRANSITION LOGIC**

```text
          ┌──────────┐
          │   SAFE   │
          └────┬─────┘
               |
       Suspicious activity
               |
               ▼
          ┌──────────┐
          │ WARNING  │
          └────┬─────┘
               |
        Theft condition
          satisfied
               |
               ▼
          ┌──────────┐
          │  THEFT   │
          └────┬─────┘
               |
          Reset / Clear
               |
               ▼
             SAFE
```

- Configurable surveillance zones.
- Object and person intersection checks.
- State-based threat classification.
- Automatic incident recording.
- Cloud evidence storage.

### NODE 03 | ACCIDENT DETECTION

`accident_detector.py`

**Detection Engine:** `accident_model.pt`

A dedicated AI detection module designed to identify accident events through video analysis.

- Custom YOLOv8 accident model.
- Detection confidence threshold of 0.30.
- 30-frame sliding voting window.
- Minimum 10 positive votes for alarm activation.
- Automatic evidence recording.
- ESP32 emergency signalling.
- Firebase incident synchronization.

---

## HARDWARE RESPONSE SYSTEM

<div align="center">

<img src="https://img.shields.io/badge/CONTROLLER-ESP32-00F7FF?style=for-the-badge&labelColor=080B16"/>
<img src="https://img.shields.io/badge/PROTOCOL-UDP-FF00A8?style=for-the-badge&labelColor=080B16"/>

</div>

The project integrates AI-powered detection with physical hardware to extend automated responses beyond software notifications.

| HARDWARE | RESPONSIBILITY |
|:---|:---|
| ESP32 | Wireless command reception |
| Buzzer | Audible emergency indication |
| LEDs | Visual alert indication |
| Relay Module | External circuit switching |
| Webcam | Live video acquisition |
| Computer | AI inference and processing |
| Breadboard | Hardware prototyping |

### COMMUNICATION PROTOCOL

The computer transmits UDP messages to the ESP32 whenever a relevant detection state changes.

| SIGNAL | EVENT |
|:---:|:---|
| `S` | SAFE |
| `F` | FIRE |
| `A` | ACCIDENT |

The theft module uses its configured alarm-state signalling.

The ESP32 interprets received messages and controls the connected hardware outputs according to the firmware.

---

## CLOUD INTELLIGENCE

<div align="center">

<img src="https://skillicons.dev/icons?i=firebase" height="55"/>
&nbsp;&nbsp;&nbsp;
<img src="https://img.shields.io/badge/CLOUDINARY-8C2EFF?style=for-the-badge&logo=cloudinary&logoColor=white" height="35"/>

</div>

### CLOUDINARY | EVIDENCE STORAGE

- Stores recorded incident videos.
- Generates remotely accessible evidence URLs.
- Handles asynchronous video uploads.
- Preserves incident footage for later review.

### FIREBASE | REALTIME TELEMETRY

- Firebase Authentication.
- Realtime Database integration.
- Incident metadata storage.
- Event timestamps and classifications.
- Evidence URL synchronization.
- Incident resolution status.

### INCIDENT DATA STRUCTURE

```json
{
  "type": "FIRE",
  "timestamp": "YYYY-MM-DD HH:MM:SS",
  "media_url": "CLOUDINARY_VIDEO_URL",
  "status": "UNRESOLVED",
  "owner_uid": "CAMERA_OWNER_UID"
}
```

---

## MONITORING DASHBOARD

The web interface acts as the centralized monitoring layer of the system.

**Dashboard components**

- Firebase Authentication.
- User-specific incident feeds.
- Live incident synchronization.
- Threat classification and timestamps.
- Cloud-hosted video evidence playback.
- Incident resolution tracking.

**Frontend:** HTML · Tailwind CSS · JavaScript

---

## TECHNOLOGY STACK

<div align="center">

### CORE DEVELOPMENT

<img src="https://skillicons.dev/icons?i=python,cpp,html,css,js" />

### COMPUTER VISION & AI

<img src="https://skillicons.dev/icons?i=opencv,pytorch,tensorflow" />

### CLOUD & DEVELOPMENT TOOLS

<img src="https://skillicons.dev/icons?i=firebase,git,github,vscode,linux,tailwind" />

</div>

| CATEGORY | TECHNOLOGY |
|:---|:---|
| Programming | Python 3.10+ |
| Computer Vision | OpenCV, NumPy |
| Deep Learning | Ultralytics YOLOv8 |
| Embedded Systems | ESP32 |
| Communication | UDP Sockets |
| Cloud Storage | Cloudinary |
| Database | Firebase Realtime Database |
| Authentication | Firebase Auth |
| Frontend | HTML, Tailwind CSS, JavaScript |
| Video Processing | OpenCV VideoWriter |

---

## PROJECT STRUCTURE

```text
AI-SMART-SURVEILLANCE/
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

*Illustrative repository structure. Adjust folder and file names to match your actual implementation.*

---

## INSTALLATION & DEPLOYMENT

### SYSTEM REQUIREMENTS

- Python 3.10+
- Webcam or compatible video input
- ESP32 development board
- Required YOLOv8 model weights
- Firebase project credentials
- Cloudinary account

### INITIALIZE ENVIRONMENT

```bash
git clone https://github.com/YOUR_USERNAME/AI-SMART-SURVEILLANCE.git

cd AI-SMART-SURVEILLANCE

python -m venv venv
```

Activate the environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### INSTALL DEPENDENCIES

```bash
pip install opencv-python numpy ultralytics
pip install cloudinary firebase-admin
```

### CONFIGURE THE SYSTEM

Configure the following:

- YOLOv8 model weight paths.
- Webcam device index.
- Cloudinary credentials.
- Firebase service account credentials.
- Firebase Realtime Database URL.
- ESP32 IP address and UDP port.

Never upload API secrets, Firebase private keys or service account files to a public repository.

### LAUNCH DETECTION

```bash
python fire_detector.py
```

```bash
python theft_detector.py
```

```bash
python accident_detector.py
```

Flash the ESP32 firmware separately and ensure that the controller is reachable through the configured network.

---

## DEVELOPMENT ROADMAP

| FEATURE | STATUS |
|:---|:---:|
| Webcam video acquisition | COMPLETE |
| YOLOv8 integration | COMPLETE |
| Fire detection | COMPLETE |
| Theft detection | COMPLETE |
| Accident detection | COMPLETE |
| ESP32 hardware integration | COMPLETE |
| Physical alert generation | COMPLETE |
| Incident video recording | COMPLETE |
| Cloudinary integration | COMPLETE |
| Firebase synchronization | COMPLETE |
| Mobile push notifications | PLANNED |
| LCD alert display | PLANNED |
| Advanced fall detection | PLANNED |
| Expanded threat classification | PLANNED |

*Status reflects documented implementation; quantitative accuracy and reliability require controlled testing.*

---

## SECURITY & RELIABILITY

- Local AI inference reduces dependence on continuous cloud processing.
- Asynchronous uploads prevent cloud operations from blocking the detection loop.
- Firebase security rules should restrict unauthorized access.
- Private credentials must be stored outside version control.
- Hardware relay connections must be electrically verified.
- Detection models require validation under different lighting and environmental conditions.

**Note:** This is a prototype and should not be treated as a certified fire, security or emergency-response system.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&height=180&color=0:050510,50:300A50,100:002B40&text=SYSTEM%20ONLINE&fontSize=42&fontColor=00F7FF&stroke=FF00A8&animation=twinkling&desc=INTELLIGENCE%20BEYOND%20SURVEILLANCE&descSize=13&descColor=FF4FD8&descAlignY=75" width="100%"/>

### AI-BASED SMART SURVEILLANCE SYSTEM

`COMPUTER VISION` &nbsp; `EDGE AI` &nbsp; `EMBEDDED SYSTEMS` &nbsp; `CLOUD TELEMETRY`

**OBSERVE. ANALYZE. DETECT. RESPOND.**

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=14&duration=2500&pause=1000&color=00F7FF&center=true&vCenter=true&width=450&lines=THE+FUTURE+OF+SURVEILLANCE+IS+INTELLIGENT.;END+OF+TRANSMISSION." />

</div>
