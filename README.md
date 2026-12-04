<div align="center">

<img src="[https://capsule-render.vercel.app/api?type=rect&color=0:09090b,45:2e1065,80:be185d,100:0891b2&height=170&section=header&text=NETWATCH%20//%20SURVEILLANCE&fontSize=36&fontColor=00f3ff&fontAlignY=42&desc=EDGE%20AI%20THREAT%20DETECTION%20%2B%20CLOUD%20TELEMETRY&descAlignY=66&descSize=13&descColor=ff007f](https://capsule-render.vercel.app/api?type=rect&color=0:09090b,45:2e1065,80:be185d,100:0891b2&height=170&section=header&text=NETWATCH%20//%20SURVEILLANCE&fontSize=36&fontColor=00f3ff&fontAlignY=42&desc=EDGE%20AI%20THREAT%20DETECTION%20%2B%20CLOUD%20TELEMETRY&descAlignY=66&descSize=13&descColor=ff007f)" width="100%" />

<img src="[https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=16&duration=2400&pause=800&color=FF007F&center=true&vCenter=true&width=660&lines=%5BSYS_ONLINE%5D+YOLOv8+%2B+OPENCV+REAL-TIME+INFERENCE;%5BTHREAT_MATRIX%5D+FIRE+%2F%2F+THEFT+%2F%2F+ACCIDENT+NODES;%5BBUFFER_LOCK%5D+PRE-INCIDENT+ROLLING+FRAME+CAPTURE;%5BUPLINK_ACTIVE%5D+CLOUDINARY+%2B+FIREBASE+TELEMETRY](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=16&duration=2400&pause=800&color=FF007F&center=true&vCenter=true&width=660&lines=%5BSYS_ONLINE%5D+YOLOv8+%2B+OPENCV+REAL-TIME+INFERENCE;%5BTHREAT_MATRIX%5D+FIRE+%2F%2F+THEFT+%2F%2F+ACCIDENT+NODES;%5BBUFFER_LOCK%5D+PRE-INCIDENT+ROLLING+FRAME+CAPTURE;%5BUPLINK_ACTIVE%5D+CLOUDINARY+%2B+FIREBASE+TELEMETRY)" alt="Cyberpunk Telemetry" />

<br/>

<img src="[https://img.shields.io/badge/CORE-PYTHON%203.10+-09090b?style=for-the-badge&logo=python&logoColor=00f3ff&labelColor=18181b](https://img.shields.io/badge/CORE-PYTHON%203.10+-09090b?style=for-the-badge&logo=python&logoColor=00f3ff&labelColor=18181b)" alt="Python" />
<img src="[https://img.shields.io/badge/VISION-OPENCV-09090b?style=for-the-badge&logo=opencv&logoColor=ff007f&labelColor=18181b](https://img.shields.io/badge/VISION-OPENCV-09090b?style=for-the-badge&logo=opencv&logoColor=ff007f&labelColor=18181b)" alt="OpenCV" />
<img src="[https://img.shields.io/badge/NEURAL-YOLOv8-09090b?style=for-the-badge&logo=yolo&logoColor=00f3ff&labelColor=18181b](https://img.shields.io/badge/NEURAL-YOLOv8-09090b?style=for-the-badge&logo=yolo&logoColor=00f3ff&labelColor=18181b)" alt="YOLOv8" />
<img src="[https://img.shields.io/badge/DB-FIREBASE-09090b?style=for-the-badge&logo=firebase&logoColor=facc15&labelColor=18181b](https://img.shields.io/badge/DB-FIREBASE-09090b?style=for-the-badge&logo=firebase&logoColor=facc15&labelColor=18181b)" alt="Firebase" />
<img src="[https://img.shields.io/badge/VAULT-CLOUDINARY-09090b?style=for-the-badge&logo=cloudinary&logoColor=ff007f&labelColor=18181b](https://img.shields.io/badge/VAULT-CLOUDINARY-09090b?style=for-the-badge&logo=cloudinary&logoColor=ff007f&labelColor=18181b)" alt="Cloudinary" />
<img src="[https://img.shields.io/badge/HUD-TAILWIND%20CSS-09090b?style=for-the-badge&logo=tailwind-css&logoColor=00f3ff&labelColor=18181b](https://img.shields.io/badge/HUD-TAILWIND%20CSS-09090b?style=for-the-badge&logo=tailwind-css&logoColor=00f3ff&labelColor=18181b)" alt="Tailwind CSS" />

</div>

---

### `// 01. SYSTEM_BRIEF`

> **STATUS:** `ACTIVE` | **MODE:** `EDGE_AUTONOMOUS` | **LATENCY:** `LOW`

**Smart Surveillance Portal** turns a standard webcam feed into an edge threat-detection pipeline. Frames are analyzed locally in real time, buffered prior to trigger events, saved as `.webm` clips, uploaded asynchronously to Cloudinary, and streamed to a Firebase-backed web dashboard.

---

### `// 02. THREAT_MODULES`

| ID | MODULE | ENGINE | TRIGGER LOGIC |
| :--- | :--- | :--- | :--- |
| `NODE_01` | `fire_detector.py` | `fire_model.pt` + HSV | YOLOv8 detection + HSV flame pixel check (`15/30` frame vote) |
| `NODE_02` | `theft_detector.py` | `yolov8n.pt` + Hotbox | State machine (`SAFE` -> `WARNING` -> `THEFT`) on target zones |
| `NODE_03` | `accident_detector.py` | `accident_model.pt` | Sliding-window collision confidence vote (`10/30` frames) |
| `HUD_00` | `index.html` | Firebase Auth + RTDB | Per-user alert feed with live `.webm` evidence playback |

---

### `// 03. DATA_PIPELINE`

```text
[Webcam Feed] -> [OpenCV + Rolling Pre-Buffer] -> [YOLOv8 Inference]
                                                        |
               +----------------------------------------+
               v
       [Alarm Triggered]
               |
               v
    [Save .webm Clip] -> [Async Upload: Cloudinary] -> [Firebase RTDB] -> [index.html HUD]
// 04. DIRECTORY_TREE
smart-surveillance-portal/
|-- index.html             # Firebase-authenticated live dashboard
|-- fire_detector.py       # Hybrid YOLOv8 + HSV fire detector
|-- theft_detector.py      # Hotbox intrusion & theft detector
|-- accident_detector.py   # Traffic accident detector
|-- .env.example           # Environment variable template
`-- .gitignore             # Ignores secrets, .env, and local clips
git clone https://github.com/Tej2087/smart-surveillance-portal.git
cd smart-surveillance-portal
pip install ultralytics opencv-python numpy cloudinary firebase-admin
cp .env.example .env
python fire_detector.py
