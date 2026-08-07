from fastapi import APIRouter, Query
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv

import os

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

