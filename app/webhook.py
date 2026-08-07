from fastapi import APIRouter

webhook_router = APIRouter()

#create an endpoint: webhook
@webhook_router.get("/webhook/")
def webhook():
    return {
        "status": "webhook endpoint is working!"
    }

