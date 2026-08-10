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

    #extract message data
    #validation
    if data["object"] == "whatsapp_business_account":
        print("from whatsapp: valid[yes]")
    else:
        print("from whatsapp: invalid")

    ##Handling messages
    print(data, "\n")

    #send response to msgs
    try:

        send_text_message(data=data)

        return {
            "success_status": "True"
        }

    except httpx.ConnectError:
        print("Network was interrupted, try again!")
        return {
            "success_status": "False"
        }

