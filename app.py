from flask import Flask, request
import requests
import os

app = Flask(__name__)

PAGE_ACCESS_TOKEN = "EAAaiph6MBBoBTHTnZC1HcFVO1WR95Nzol099FqjhekpFHTsQgtZAKzj5ZA03lN4RrrirGMQ49B63ZBvaQ2xKWlqSZAw8SNaxdBSGUKw9FrBSRw2u9FWzPQI0AtXv5OwZAPyAZCpp0WS3HpHv24r7MYds9pqDxiGfUUGLRaaKPwqO4hRZAn3JOAu0Q0KTxX0lPiYcW6v2BAZDZD"
VERIFY_TOKEN = "takashi123"

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get("hub.mode") == "subscribe" and request.args.get("hub.challenge"):
        if request.args.get("hub.verify_token") == VERIFY_TOKEN:
            return request.args["hub.challenge"], 200
        else:
            return "Verify token mismatch", 403
    return "Hello", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print(data)
    return "ok", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))o
