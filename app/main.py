from fastapi import FastAPI
from .webhook import webhook_router
from .notification import notify_router

#config app settings
app = FastAPI(title="Kwotit")

#create an endpoint: /
@app.get("/")
def home():
    return {
        "message": "Kwotit is running now!"
    }


app.include_router(router=webhook_router)
app.include_router(router=notify_router)

