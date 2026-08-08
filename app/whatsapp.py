import httpx
import os
from dotenv import load_dotenv

load_dotenv()

PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
VERSION = "v26.0"
TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")

#respond to the sender
def send_text_message(data):

    response_URL = f"https://graph.facebook.com/{VERSION}/{PHONE_NUMBER_ID}/messages/"

    #msg body/payload
    payload = {
        "messaging_product": "whatsapp",
        "to": data["entry"][0]["changes"][0]["value"]["messages"][0]["from"],
        "type": "text",
        "text": {
            "body": "Hello! Thanks for contacting KwoTit :)"
        }
    }
    
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    response = httpx.request(url=response_URL, headers=headers, data=payload, method="POST")

    return response.json()


