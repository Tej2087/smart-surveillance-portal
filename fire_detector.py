import os
import socket
import threading
import time
from collections import deque
from datetime import datetime

import cloudinary
import cloudinary.uploader
import cv2
import firebase_admin
import numpy as np
from firebase_admin import credentials, db
from ultralytics import YOLO

CAMERA_OWNER_UID = os.getenv("CAMERA_OWNER_UID", "kllTeM3dE5TM1MSqLNAxmiXSoGr2")

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME", "wwend8vd"),
    api_key=os.getenv("CLOUDINARY_API_KEY", "173351359677691"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET", ""),
)

FIREBASE_CRED_PATH = os.getenv("FIREBASE_CRED_PATH", "serviceAccountKey.json")
FIREBASE_DB_URL = os.getenv(
    "FIREBASE_DB_URL", "https://smart-surveillance-a7b90-default-rtdb.firebaseio.com/"
)

if not firebase_admin._apps and os.path.exists(FIREBASE_CRED_PATH):
    cred = credentials.Certificate(FIREBASE_CRED_PATH)
    firebase_admin.initialize_app(cred, {"databaseURL": FIREBASE_DB_URL})

def upload_to_cloud(video_file_path):
    print(f"--> [BACKGROUND] Waiting before uploading {video_file_path}...")
    time.sleep(1.5)
    print("--> [BACKGROUND] Uploading to Cloudinary...")
    try:
        upload_response = cloudinary.uploader.upload(
            video_file_path, resource_type="video"
        )
        public_video_url = upload_response["secure_url"]
        print(f"--> [SUCCESS] Video live at: {public_video_url}")

        if firebase_admin._apps:
            incident_ref = db.reference("incidents")
            incident_ref.push(
                {
                    "type": "FIRE",
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "media_url": public_video_url,
                    "status": "UNRESOLVED",
                    "owner_uid": CAMERA_OWNER_UID,
                }
            )
            print("--> [SUCCESS] Database updated! Dashboard is live.")
    except Exception as e:
        print(f"--> [ERROR] Upload failed: {e}")

ESP32_IP = os.getenv("ESP32_IP", "10.18.255.246")
ESP32_PORT = int(os.getenv("ESP32_PORT", "4210"))
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

os.makedirs("fire_evidence", exist_ok=True)

try:
    model = YOLO("fire_model.pt")
except Exception as e:
    print(f"Error loading AI model: {e}")
    raise SystemExit(1)

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
if not cap.isOpened():
    print("External webcam not found. Falling back to laptop camera...")
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

CONF_THRESH = 0.20
VOTE_WINDOW = 30
MIN_VOTES = 15
LOWER_FIRE_HSV = np.array([15, 40, 150], dtype=np.uint8)
UPPER_FIRE_HSV = np.array([35, 255, 255], dtype=np.uint8)

frame_votes = deque(maxlen=VOTE_WINDOW)
pre_buffer = deque(maxlen=30)
current_network_state = "S"

is_recording = False
post_record_frames = 0
video_writer = None
already_recorded_this_alarm = False
video_path = ""

print("System Active. Monitoring for Fire...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    pre_buffer.append(frame.copy())
    results = model(frame, imgsz=320, stream=True)
    valid_fire_this_frame = False
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    for r in results:
        for box in r.boxes:
            conf = float(box.conf[0])
            if conf >= CONF_THRESH:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                x1, y1 = max(0, x1), max(0, y1)
                roi_hsv = hsv_frame[y1:y2, x1:x2]

                if roi_hsv.size > 0:
                    fire_mask = cv2.inRange(roi_hsv, LOWER_FIRE_HSV, UPPER_FIRE_HSV)
                    hot_pixels = cv2.countNonZero(fire_mask)
                    total_pixels = roi_hsv.shape[0] * roi_hsv.shape[1]

                    if total_pixels > 0 and (hot_pixels / total_pixels) > 0.05:
                        valid_fire_this_frame = True
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                        cv2.putText(
                            frame,
                            f"FIRE DETECTED {conf:.2f}",
                            (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 0, 255),
                            2,
                        )

    frame_votes.append(1 if valid_fire_this_frame else 0)
    vote_count = sum(frame_votes)
    system_in_alarm = vote_count >= MIN_VOTES

    if system_in_alarm:
        if not is_recording and not already_recorded_this_alarm:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            video_path = f"fire_evidence/fire_{timestamp}.webm"
            h, w = frame.shape[:2]

            video_writer = cv2.VideoWriter(
                video_path, cv2.VideoWriter_fourcc(*"VP80"), 8.0, (w, h)
            )
            for b_frame in pre_buffer:
                video_writer.write(b_frame)

            is_recording = True
            post_record_frames = 40
            already_recorded_this_alarm = True
            print(f"--> [EMERGENCY] Recording evidence clip: {video_path}")
    else:
        already_recorded_this_alarm = False

    if is_recording:
        video_writer.write(frame)
        cv2.putText(
            frame,
            f"[REC] Uploading in {post_record_frames}...",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2,
        )
        post_record_frames -= 1

        if post_record_frames <= 0:
            is_recording = False
            video_writer.release()
            print("--> Local video saved. Spawning background upload thread...")
            threading.Thread(
                target=upload_to_cloud, args=(video_path,), daemon=True
            ).start()

    new_network_state = "F" if system_in_alarm else "S"
    if new_network_state != current_network_state:
        current_network_state = new_network_state
        print(f"Wireless Trigger Sent to ESP32: {current_network_state}")
        try:
            sock.sendto(current_network_state.encode(), (ESP32_IP, ESP32_PORT))
        except OSError as e:
            print(f"--> [WARN] UDP send failed: {e}")

    status_text = (
        f"ALARM ACTIVE ({vote_count}/{VOTE_WINDOW})"
        if system_in_alarm
        else f"SAFE - Monitoring ({vote_count}/{VOTE_WINDOW})"
    )
    status_color = (0, 0, 255) if system_in_alarm else (255, 0, 0)
    cv2.putText(
        frame, status_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2
    )

    cv2.imshow("Smart Surveillance - Edge Node", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
if video_writer and is_recording:
    video_writer.release()
cv2.destroyAllWindows()
sock.close()
