from fastapi import FastAPI
from backend.route import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def home():
    return {"message":"API server is working"}