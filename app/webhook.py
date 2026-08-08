from fastapi import APIRouter, Query, Request
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv

from .whatsapp import send_text_message

import os, httpx

load_dotenv()
webhook_router = APIRouter()

#create an endpoint: GET webhook
@webhook_router.get("/webhook")
def webhook(
    hub_mode: str = Query(alias="hub.mode"),
    hub_verify_token: str = Query(alias="hub.verify_token"),
    hub_challenge: str = Query(alias="hub.challenge"),
):

    if (hub_mode == "subscribe" and hub_verify_token == os.getenv("VERIFY_TOKEN")):
        return PlainTextResponse(hub_challenge)
    else:
        return {
            "error": "Access denied!"
        }
    
#create an endpoint: POST webhook
@webhook_router.post("/webhook")
async def receive_message(request: Request):
    #request for data
    data = await request.json()
    message = "None"

    #extract message data
    #validation
    if data["object"] == "whatsapp_business_account":
        print("from whatsapp: valid[yes]")
    else:
        print("from wa: invalid")

    #Check event type
    try:
        if data["entry"][0]["changes"][0]["value"]["messages"]:
            print("This is a message event! :)")

            #check message event type: text,audio or image
            #message type handling
            if data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]:
                print("Message event type: TEXT \n")

                #update message var val
                message = data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
            else:
                print("Other events!")

    except KeyError as e:
        print("A key is missing")
    finally:
        print(f"Message received: {message}")

    #send msg or response
    try:
        res = send_text_message(data=data)
        print(res)
    except httpx.ConnectError:
        print("Network was interrupted, try again!")
    
    return {
        "success": "True"
    }

