from ultralytics import YOLO
import cv2
import time
from datetime import datetime
from AlertManager import AlertManager

model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

CONFIDENCE_THRESHOLD = 0.5
ENTRY_CONFIRM_DURATION = 1.0
EXIT_GRACE_DURATION = 5.0

# Initialize alert manager
alert_manager = AlertManager()

# State
session_active = False
entry_time = None
last_seen_time = None
person_detected_start = None

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Failed to read frame.")
        break

    results = model(frame, verbose=False)
    
    current_person_detected = False
    for box in results[0].boxes:
        conf = float(box.conf[0])
        cls_id = int(box.cls[0])
        cls_name = model.names[cls_id]
        if cls_name == 'person' and conf > CONFIDENCE_THRESHOLD:
            current_person_detected = True
            break

    current_time = datetime.now()

    if session_active:
        if current_person_detected:
            last_seen_time = current_time
        else:
            if (current_time - last_seen_time).total_seconds() >= EXIT_GRACE_DURATION:
                # Log exit and update alert
                exit_time = current_time
                print(f"[EXIT] Person exited at: {exit_time}")
                if alert_manager.is_alert_active:
                    alert_manager.update_alert_on_exit(exit_time)
                session_active = False
                entry_time = None
                last_seen_time = None
                person_detected_start = None

    else:
        if current_person_detected:
            if person_detected_start is None:
                person_detected_start = current_time
            else:
                if (current_time - person_detected_start).total_seconds() >= ENTRY_CONFIRM_DURATION:
                    # Start session and create alert
                    session_active = True
                    entry_time = current_time
                    last_seen_time = current_time
                    person_detected_start = None
                    print(f"[ENTRY] Person confirmed at: {entry_time}")
                    if not alert_manager.is_alert_active:
                        alert_manager.create_alert(entry_time)

        else:
            person_detected_start = None

    annotated_frame = results[0].plot()
    cv2.imshow("Person Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
    time.sleep(0.05)

# Final exit
if session_active:
    exit_time = datetime.now()
    print(f"[FINAL EXIT] Person exited at: {exit_time}")
    alert_manager.update_alert_on_exit(exit_time)

cap.release()
cv2.destroyAllWindows()