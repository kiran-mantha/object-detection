# Object Detection Alert System

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-vision-green?logo=opencv&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO-Object%20Detection-orange)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-AI-yellow)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

An object detection‑based alerting framework. Depending on the
configuration, it can detect **persons**, **animals**, or any configured
object class, raise alerts with a confirmation check, and manage alert
cooldowns to avoid false positives.

------------------------------------------------------------------------

## 🚀 Project Overview

This system leverages object detection models (e.g. YOLO) to monitor
video frames and trigger alerts when configured objects are present
continuously for a short period. After alerting, it enforces a cool-off
period before re-alerting.

### Applications

-   **Home security**: Detect intruders.
-   **Wildlife monitoring**: Detect animals entering restricted areas.
-   **Retail analytics**: Monitor customer activity.
-   **Factory safety**: Detect personnel in restricted zones.
-   **Smart surveillance**: Detect vehicles or persons in sensitive
    areas.

------------------------------------------------------------------------

## 📦 Repository Structure

    AlertManager.py      # Handles alert lifecycle
    alert_server.py      # (Optional) alert forwarding logic
    object_detect.py     # Core detection and alert loop
    requirements.txt     # Dependencies
    LICENSE              # MIT License

------------------------------------------------------------------------

## 🛠 Installation & Setup

``` bash
git clone https://github.com/kiran-mantha/object-detection.git
cd object-detection

python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

------------------------------------------------------------------------

## ⚙️ Configuration

Configur a YAML or JSON file like this:

``` yaml
classes_to_monitor:
  - person
  - dog
confidence_threshold: 0.6
confirm_time: 1.0       # seconds
cooldown_time: 5.0      # seconds
model_path: yolov8n.pt
```

Then run the detector with:

``` bash
python object_detect.py --config config.yaml
# (or)
python object_detect.py --config config.json
```

------------------------------------------------------------------------

## 🔁 Alert Logic

1.  Detect objects using YOLO.
2.  Confirm sustained presence (≥ 1 second).
3.  Raise an alert.
4.  Wait for the cool-off period to mark exit.

------------------------------------------------------------------------

## 🚧 Enhancements

-   Support for multiple cameras
-   Real-time web dashboard
-   Integration with IoT edge devices (Raspberry Pi, Jetson)
-   Cloud alert forwarding
-   Push/email notifications

------------------------------------------------------------------------

## 🧪 Example Run

``` bash
python object_detect.py --config config.json
```
- In another terminal :
```bash
python alert_server.py
```

------------------------------------------------------------------------

## 📄 License

Licensed under the **[MIT License](./LICENSE) © 2025 Kiran Mantha**.
