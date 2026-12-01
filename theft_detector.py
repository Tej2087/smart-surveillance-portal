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

ESP32_IP = os.getenv("ESP32_IP", "10.18.255.246")
ESP32_PORT = int(os.getenv("ESP32_PORT", "4210"))
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

os.makedirs("captured_faces", exist_ok=True)

try:
    model = YOLO("yolov8n.pt")
except Exception as e:
    print(f"Error loading AI model: {e}")
    raise SystemExit(1)

TARGET_CLASSES = [24, 26, 39, 41, 63, 64, 67, 73, 76]

hotboxes = [{"id": 1, "coords": [220, 110, 420, 370], "state": "SAFE"}]


def check_intersection(box1, box2):
    x_left = max(box1[0], box2[0])
    y_top = max(box1[1], box2[1])
    x_right = min(box1[2], box2[2])
    y_bottom = min(box1[3], box2[3])
    return x_right > x_left and y_bottom > y_top


def process_and_upload(video_file_path):
    """Background thread to upload video without freezing the camera feed."""
    time.sleep(1.5)

    try:
        print("--> Uploading to Cloudinary...")
        upload_response = cloudinary.uploader.upload(
            video_file_path, resource_type="video"
        )
        public_video_url = upload_response["secure_url"]
        print(f"--> [SUCCESS] Video live at: {public_video_url}")

        if firebase_admin._apps:
            print("--> Logging incident to Firebase...")
            incident_ref = db.reference("incidents")
            incident_ref.push(
                {
                    "type": "THEFT",
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "media_url": public_video_url,
                    "status": "UNRESOLVED",
                    "owner_uid": CAMERA_OWNER_UID,
                }
            )
            print("--> [SUCCESS] Database updated! Dashboard will refresh.")
    except Exception as e:
        print(f"--> [ERROR] Upload failed: {e}")


cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

current_network_state = "S"

FPS = 8.0
PRE_BUFFER_SECONDS = 3
RECORD_SECONDS = 5
pre_buffer = deque(maxlen=int(FPS * PRE_BUFFER_SECONDS))
is_recording = False
post_record_frames = 0
video_writer = None
already_recorded_this_alarm = False
video_path = ""

print("System Active. Monitoring for Theft...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    if not is_recording:
        pre_buffer.append(frame.copy())

    results = model(frame, imgsz=320, stream=True, verbose=False)

    for hb in hotboxes:
        hb["person_inside"] = False
        hb["object_inside"] = False

    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            det_box = [x1, y1, x2, y2]

            for hb in hotboxes:
                if check_intersection(det_box, hb["coords"]):
                    if cls_id == 0:
                        hb["person_inside"] = True
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 165, 255), 2)
                    elif cls_id in TARGET_CLASSES:
                        hb["object_inside"] = True
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 0), 2)

    system_theft_active = False

    for hb in hotboxes:
        if hb["state"] == "SAFE":
            if hb["person_inside"]:
                hb["state"] = "WARNING"

        elif hb["state"] == "WARNING":
            if not hb["person_inside"]:
                if hb["object_inside"]:
                    hb["state"] = "SAFE"
                else:
                    hb["state"] = "THEFT"

        elif hb["state"] == "THEFT":
            if hb["object_inside"]:
                hb["state"] = "SAFE"

        color = (255, 0, 0)
        text = f"Box {hb['id']}: SAFE"

        if hb["state"] == "WARNING":
            color = (0, 165, 255)
            text = f"Box {hb['id']}: WARNING (Intrusion)"

        elif hb["state"] == "THEFT":
            color = (0, 0, 255)
            text = f"Box {hb['id']}: THEFT DETECTED!"
            system_theft_active = True

            if not is_recording and not already_recorded_this_alarm:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                video_path = f"captured_faces/theft_{timestamp}.webm"
                h, w = frame.shape[:2]

                video_writer = cv2.VideoWriter(
                    video_path, cv2.VideoWriter_fourcc(*"VP80"), FPS, (w, h)
                )

                while pre_buffer:
                    video_writer.write(pre_buffer.popleft())

                is_recording = True
                post_record_frames = int(FPS * RECORD_SECONDS)
                already_recorded_this_alarm = True
                print(f"--> [EMERGENCY] Recording theft clip: {video_path}")

        cv2.rectangle(
            frame,
            (hb["coords"][0], hb["coords"][1]),
            (hb["coords"][2], hb["coords"][3]),
            color,
            2,
        )
        cv2.putText(
            frame,
            text,
            (hb["coords"][0], hb["coords"][1] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            2,
        )

    if not system_theft_active:
        already_recorded_this_alarm = False

    if is_recording:
        video_writer.write(frame)
        cv2.putText(
            frame, "[REC]", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2
        )
        post_record_frames -= 1

        if post_record_frames <= 0:
            is_recording = False
            video_writer.release()
            print("--> Local video saved. Initiating background upload...")
            threading.Thread(
                target=process_and_upload, args=(video_path,), daemon=True
            ).start()

    new_network_state = "F" if system_theft_active else "S"
    if new_network_state != current_network_state:
        current_network_state = new_network_state
        print(f"Hardware Trigger Sent to ESP32: {current_network_state}")
        try:
            sock.sendto(current_network_state.encode(), (ESP32_IP, ESP32_PORT))
        except OSError as e:
            print(f"--> [WARN] UDP send failed: {e}")

    cv2.imshow("Smart Surveillance - Advanced Theft Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
if video_writer and is_recording:
    video_writer.release()
cv2.destroyAllWindows()
sock.close()
