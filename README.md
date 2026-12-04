<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:09090b,45:2e1065,80:be185d,100:0891b2&height=180&section=header&text=NETWATCH%20//%20SURVEILLANCE&fontSize=38&fontColor=00f3ff&fontAlignY=42&desc=EDGE%20AI%20THREAT%20DETECTION%20%2B%20CLOUD%20TELEMETRY%20NODE&descAlignY=66&descSize=13&descColor=ff007f" width="100%" />

  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=17&duration=2500&pause=800&color=FF007F&center=true&vCenter=true&width=680&lines=%5BSYS_ONLINE%5D+YOLOv8+%2B+OPENCV+REAL-TIME+INFERENCE;%5BTHREAT_MATRIX%5D+FIRE+%2F%2F+THEFT+%2F%2F+ACCIDENT+NODES;%5BBUFFER_LOCK%5D+PRE-INCIDENT+ROLLING+FRAME+CAPTURE;%5BUPLINK_ACTIVE%5D+CLOUDINARY+%2B+FIREBASE+TELEMETRY" alt="Cyberpunk Telemetry" />

  <br/>

  <img src="https://img.shields.io/badge/CORE-PYTHON%203.10+-09090b?style=for-the-badge&logo=python&logoColor=00f3ff&labelColor=18181b" alt="Python" />
  <img src="https://img.shields.io/badge/VISION-OPENCV-09090b?style=for-the-badge&logo=opencv&logoColor=ff007f&labelColor=18181b" alt="OpenCV" />
  <img src="https://img.shields.io/badge/NEURAL-YOLOv8-09090b?style=for-the-badge&logo=yolo&logoColor=00f3ff&labelColor=18181b" alt="YOLOv8" />
  <img src="https://img.shields.io/badge/DB-FIREBASE-09090b?style=for-the-badge&logo=firebase&logoColor=facc15&labelColor=18181b" alt="Firebase" />
  <img src="https://img.shields.io/badge/VAULT-CLOUDINARY-09090b?style=for-the-badge&logo=cloudinary&logoColor=ff007f&labelColor=18181b" alt="Cloudinary" />
  <img src="https://img.shields.io/badge/HUD-TAILWIND%20CSS-09090b?style=for-the-badge&logo=tailwind-css&logoColor=00f3ff&labelColor=18181b" alt="Tailwind CSS" />

</div>

---

### `// 01. SYSTEM_BRIEF`

> **STATUS:** `ACTIVE` | **MODE:** `EDGE_AUTONOMOUS` | **LATENCY:** `LOW`

**Smart Surveillance Portal** overrides passive camera feeds with real-time neural threat detection. Optical frames are processed locally on the edge node, buffered prior to trigger events, encoded into `.webm` evidence packets, and uplinked asynchronously to an encrypted web command HUD.

---

### `// 02. THREAT_MODULES`

| MODULE ID | DESIGNATION | DETECTION ENGINE | TRIGGER LOGIC |
| :--- | :--- | :--- | :--- |
| **`NODE_01`** | **PYRO_SCAN** (`fire_detector.py`) | `fire_model.pt` + HSV Mask | Dual-layer YOLOv8 confidence + HSV thermal pixel ratio (`15/30` frame vote) |
| **`NODE_02`** | **ZONE_LOCK** (`theft_detector.py`) | `yolov8n.pt` + Hotbox ROI | Deterministic state machine (`SAFE` -> `WARNING` -> `THEFT`) |
| **`NODE_03`** | **IMPACT_NET** (`accident_detector.py`) | `accident_model.pt` | Sliding-window collision confidence voting (`10/30` frame vote) |
| **`HUD_00`** | **COMMAND_PORTAL** (`index.html`) | Firebase Auth + RTDB | User-scoped live telemetry feed with inline `.webm` evidence playback |

---

### `// 03. DATA_PIPELINE` text
[ OPTICAL SENSOR ]
|
v
+--------------------------+      +------------------------------+
|  ROLLING PRE-BUFFER      |----->|  YOLOv8 + OPENCV INFERENCE   |
|  (30-Frame Deque Memory) |      |  Fire // Theft // Accident   |
+--------------------------+      +--------------+---------------+
|
[ ALARM TRIGGER ]
|
v
+--------------------------+      +------------------------------+
|  COMMAND CENTER HUD      |<-----|  ASYNC CLOUD UPLINK          |
|  index.html (Live Feed)  |      |  .webm -> Cloudinary -> RTDB   |
+--------------------------+      +------------------------------+


---

### `// 04. DIRECTORY_TREE`

text
smart-surveillance-portal/
├── index.html             # Dark-mode Firebase Command Center HUD
├── fire_detector.py       # Hybrid YOLOv8 + HSV thermal fire scanner
├── theft_detector.py      # Protected-zone intrusion & theft state machine
├── accident_detector.py   # Real-time vehicular collision detector
├── .env.example           # Environment key template
└── .gitignore             # Blocks local keys, .env, and raw video clips


---

### `// 05. DEPLOYMENT_SEQUENCE`

**1. Clone & Install Dependencies**
bash
git clone https://github.com/Tej2087/smart-surveillance-portal.git
cd smart-surveillance-portal
pip install ultralytics opencv-python numpy cloudinary firebase-admin


**2. Inject Environment Keys**
bash
cp .env.example .env

Add your CLOUDINARY_API_SECRET and CAMERA_OWNER_UID inside .env
Place Firebase Admin SDK JSON locally as serviceAccountKey.json (git-ignored)

**3. Execute Edge Node**
bash
python fire_detector.py      # Launch Pyro Scanner
python theft_detector.py     # Launch Zone Lock
python accident_detector.py  # Launch Impact Net

*(Press **`q`** inside the optical feed window to terminate the node cleanly.)*

**4. Boot Command HUD**
Open `index.html` in your browser, authenticate via Firebase, and monitor live incoming threat packets scoped to your `CAMERA_OWNER_UID`.

---

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0891b2,30:be185d,70:2e1065,100:09090b&height=60&section=footer" width="100%" />
</div>
