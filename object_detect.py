import cv2
import time
import yaml
import json
from datetime import datetime
from ultralytics import YOLO
from AlertManager import AlertManager
import argparse
import os

# ------------------------------
# CONFIGURATION LOADING
# ------------------------------
def load_config(config_path):
    """Load configuration from YAML or JSON file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, 'r') as f:
        if config_path.endswith('.yaml') or config_path.endswith('.yml'):
            return yaml.safe_load(f)
        elif config_path.endswith('.json'):
            return json.load(f)
        else:
            raise ValueError("Config file must be .yaml/.yml or .json")

# ------------------------------
# MAIN SCRIPT
# ------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Configurable Object Detection Alert System")
    parser.add_argument('--config', type=str, default='config.yaml', help='Path to config file')
    args = parser.parse_args()

    config = load_config(args.config)

    CLASSES_TO_MONITOR = config.get('classes_to_monitor', ['person'])
    CONFIDENCE_THRESHOLD = config.get('confidence_threshold', 0.5)
    ENTRY_CONFIRM_DURATION = config.get('confirm_time', 1.0)
    EXIT_GRACE_DURATION = config.get('cooldown_time', 5.0)
    MODEL_PATH = config.get('model_path', 'yolov8n.pt')

    CAMERA_INDEX = config.get('camera_index', 0)
    FRAME_WIDTH = config.get('frame_width', 640)
    FRAME_HEIGHT = config.get('frame_height', 480)

    # Initialize model and camera
    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    # Initialize alert manager
    alert_manager = AlertManager()

    # State variables
    session_active = False
    entry_time = None
    last_seen_time = None
    object_detected_start = None

    print(f"Monitoring classes: {CLASSES_TO_MONITOR}")
    print(f"Model: {MODEL_PATH} | Confidence ≥ {CONFIDENCE_THRESHOLD}")

    # ------------------------------
    # DETECTION LOOP
    # ------------------------------
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("Failed to read frame.")
            break

        results = model(frame, verbose=False)
        current_object_detected = False

        for box in results[0].boxes:
            conf = float(box.conf[0])
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]

            if cls_name in CLASSES_TO_MONITOR and conf > CONFIDENCE_THRESHOLD:
                current_object_detected = True
                break

        current_time = datetime.now()

        if session_active:
            if current_object_detected:
                last_seen_time = current_time
            else:
                # If object not seen for cooldown duration, mark exit
                if (current_time - last_seen_time).total_seconds() >= EXIT_GRACE_DURATION:
                    exit_time = current_time
                    print(f"[EXIT] Object exited at: {exit_time}")
                    if alert_manager.is_alert_active:
                        alert_manager.update_alert_on_exit(exit_time)
                    session_active = False
                    entry_time = None
                    last_seen_time = None
                    object_detected_start = None

        else:
            if current_object_detected:
                if object_detected_start is None:
                    object_detected_start = current_time
                else:
                    if (current_time - object_detected_start).total_seconds() >= ENTRY_CONFIRM_DURATION:
                        entry_time = current_time
                        last_seen_time = current_time
                        session_active = True
                        object_detected_start = None
                        print(f"[ENTRY] Object confirmed at: {entry_time}")
                        if not alert_manager.is_alert_active:
                            alert_manager.create_alert(entry_time)
            else:
                object_detected_start = None

        # Visualization
        annotated_frame = results[0].plot()
        cv2.imshow("Object Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        time.sleep(0.05)

    # Handle final exit if active
    if session_active:
        exit_time = datetime.now()
        print(f"[FINAL EXIT] Object exited at: {exit_time}")
        alert_manager.update_alert_on_exit(exit_time)

    cap.release()
    cv2.destroyAllWindows()
