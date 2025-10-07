from flask import Flask, request

app = Flask(__name__)

@app.route('/send_alert', methods=['POST'])
def send_alert():
    
    request_data = request.get_json()
    for key, value in request_data.items():
        print(f"{key}: {value}")
        
    alert_id = request_data['id']
    return f"Alert id: {alert_id}"

@app.route('/update_alert', methods=['POST'])
def update_alert():
    
    request_data = request.get_json()
    alert_id = request_data['id']
    
    print(f"Alert update recieved: {alert_id}")
    
    for key, value in request_data.items():
        print(f"{key}: {value}")
        
    return f"Alert id: {alert_id}"

def main():
    app.run(host='0.0.0.0', port=5001)

if __name__ == '__main__':
    main()