import httpx
import os
from dotenv import load_dotenv

load_dotenv()

PHONE_NUMBER_ID = os.getenv("PHONE61_NUMBER_ID")
VERSION = "v26.0"
TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")

#respond to the sender
def send_text_message(data):

    response_URL = f"https://graph.facebook.com/{VERSION}/{PHONE_NUMBER_ID}/messages/"

    #Algo execution ppl
    value = data["entry"][0]["changes"][0]["value"]

    #some useful vars
    messages = value.get("messages")
    statuses =  value.get("statuses")

    sender = ""
    sender_un = ""

    if messages:
        print("-📌"*58)
        print("Incoming Message!")
        message = messages[0]

        message_type = message.get("type")
        if message_type == "text":
            text = message.get("text", {}).get("body")

            sender = message.get("from")

            #get username of sender
            sender_un = value.get("contacts")[0].get("profile", {}).get("name")

            print(f"Message from: {sender} \nMessage body: {text}")

            #Conservation algo comes here

    elif statuses:
        print("Message Status UPdate!")

        status = statuses[0]
        
        print("Message status: ", status.get("status"))
    
    else:
        print("Unknown/Unhandled WA event!")

    #msg body/payload - TBSent
    payload = {
        "messaging_product": "whatsapp",
        "to": sender,
        #"to": "233246224769",- direct test
        "type": "text",
        "text": {
            "body": f"Hello {sender_un}! Thanks for contacting KwoTit :)"
        }
    }
    
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    response = httpx.request(url=response_URL, headers=headers, data=payload, method="POST")

    return response.json()

#print(send_text_message()) - for testing


