import uuid
import requests

from datetime import datetime

TIMESTAMP_FORMAT = "%Y%m%d_%H%M%S"

class AlertManager:
    def __init__(self):
        self.is_alert_active = False
        self.active_alert_data = None

    def create_alert(self, start_time):
        """Create and send a new alert. Return alert ID."""
        alert_id = str(uuid.uuid4())
        alert_data = {
            "id": alert_id,
            "message": None,
            "severity": None, # high, medium, low
            "detection_class": None, # ['person']
            "confidence": None,
            "camera_id": None,
            "serial_number": 1234,
            "latitude": 0.0,
            "longitude": 0.0,
            "start_time": start_time.isoformat(),
            "end_time": None
        }
        # Simulate sending to endpoint
        print(f"[ALERT SENT] Created alert {alert_id} at {start_time}")

        self._send_to_endpoint(alert_data)

        self.active_alert_data = alert_data
        self.is_alert_active = True
        return alert_id

    def update_alert_on_exit(self, end_time):
        """Update the active alert with exit time."""
        if not self.is_alert_active:
            print("[WARNING] No active alert to update on exit!")
            return

        self.active_alert_data["end_time"] = end_time.isoformat()
        self.active_alert_data["duration"] = (end_time - datetime.fromisoformat(self.active_alert_data["start_time"])).total_seconds()
        self.active_alert_data["message"] = "person_exited"
        
        # Send update
        print(f"[ALERT UPDATE] Updated alert {self.active_alert_data['id']} with exit at {end_time}")
        
        self._send_to_endpoint(self.active_alert_data, update=True)

        self.active_alert_data = None
        self.is_alert_active = False
        
        return self.active_alert_data

    def _send_to_endpoint(self, data, update=False):
        
        url = "/send_alert" if not update else "/update_alert"
        
        endpoint = f"http://localhost:5001{url}"
    
        requests.post(endpoint, json=data)
        pass