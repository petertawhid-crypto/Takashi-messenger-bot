from flask import Flask, request
import os
import requests

app = Flask(__name__)

PAGE_ACCESS_TOKEN = "EAAaiph6MBBoBTMOfotA8RZBR9TuC5bwvnYU3jIZBoOfZClqltVbpQd87nt1zZBs7d0fUpxjYFTXcirei1d8wXLWVRDlDjHQIgLHP3dDwHvBkLxvBGpw0KKKdHjFcGAGC5IGL1yqLflQrgV3xRq7fao1n5YX7IDdUitOKHQMTKrCZCTjvqiX0GHX2ucy0pVbtREOUM5wZDZD"

def send_message(recipient_id, message_text):
    params = {"access_token": PAGE_ACCESS_TOKEN}
    headers = {"Content-Type": "application/json"}
    data = {
        "recipient": {"id": recipient_id},
        "message": {"text": message_text}
    }
    r = requests.post("https://graph.facebook.com/v18.0/me/messages", params=params, headers=headers, json=data)

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get("hub.verify_token") == "takashi123":
        return request.args.get("hub.challenge")
    return "Wrong Token"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print(data)
    
    if data['object'] == 'page':
        for entry in data['entry']:
            for messaging_event in entry['messaging']:
                sender_id = messaging_event['sender']['id']
                if 'message' in messaging_event:
                    received_message = messaging_event['message']['text']
                    send_message(sender_id, "Tumi bolso: " + received_message)
    
    return "ok", 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
