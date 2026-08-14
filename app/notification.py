from fastapi import APIRouter

notify_router = APIRouter()

@notify_router.get("/notify")
def notify_bot(data):

    res = data.json()

    print(res)

