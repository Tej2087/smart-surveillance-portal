<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0284c7,50:06b6d4,100:0f172a&height=200&section=header&text=Smart%20Surveillance%20Portal&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=Real-Time%20Edge%20AI%20%7C%20Hazard%20Detection%20%7C%20Cloud%20Command%20Center&descAlignY=58&descSize=16" width="100%" />

  <a href="https://github.com/Tej2087/smart-surveillance-portal">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=06B6D4&center=true&vCenter=true&width=650&lines=Real-Time+Fire%2C+Theft+%26+Accident+Detection;YOLOv8+%2B+OpenCV+Edge+Inference+Pipeline;Pre-Event+Video+Buffering+%26+Cloud+Sync;Live+Firebase+Command+Center+Dashboard" alt="Typing SVG" />
  </a>

  <br/>

  <p>
    <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
    <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black" alt="YOLOv8" />
    <img src="https://img.shields.io/badge/Firebase-Realtime%20DB-FFCA28?style=for-the-badge&logo=firebase&logoColor=black" alt="Firebase" />
    <img src="https://img.shields.io/badge/Cloudinary-Media%20Storage-3448C5?style=for-the-badge&logo=cloudinary&logoColor=white" alt="Cloudinary" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-UI%20Portal-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind CSS" />
  </p>

</div>

---

## Overview

**Smart Surveillance Portal** transforms a standard webcam into an intelligent, real-time edge-AI monitoring node. The system continuously analyzes live frames for critical hazards—**Fire**, **Theft / Zone Intrusion**, and **Traffic Accidents**—buffers pre-incident footage, uploads video evidence asynchronously to the cloud, and syncs live alerts to an authenticated web dashboard.

---

## Key Features

<table>
  <tr>
    <td width="50%">
      <h3>🔥 Hybrid Fire Detection</h3>
      <p>Combines custom <code>fire_model.pt</code> YOLOv8 inference with <b>HSV color-space pixel ratio filtering</b> and multi-frame voting (<code>15/30</code> frames) to eliminate false positives.</p>
    </td>
    <td width="50%">
      <h3>🚨 Hotbox Theft State Machine</h3>
      <p>Tracks protected regions (<code>hotboxes</code>) via <code>yolov8n.pt</code> using a deterministic <b>SAFE → WARNING → THEFT</b> state machine to detect stolen objects.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>🚗 Traffic Accident Detection</h3>
      <p>Runs <code>accident_model.pt</code> with confidence thresholding and sliding-window frame voting to flag collisions in real time.</p>
    </td>
    <td width="50%">
      <h3>☁️ Pre-Event Buffer & Cloud Sync</h3>
      <p>Maintains a rolling <code>deque</code> frame buffer to capture moments <i>before</i> an alarm triggers, encoding <code>.webm</code> clips and uploading them on a background thread to <b>Cloudinary</b> & <b>Firebase</b>.</p>
    </td>
  </tr>
</table>

---

## System Architecture
