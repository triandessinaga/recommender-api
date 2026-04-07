from fastapi import FastAPI
from model import recommend
import time

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Recommendation API is running 🚀"}

@app.get("/recommend/{user_id}")
def get_recommendation(user_id: int):
    start = time.time()
    result = recommend(user_id)
    end = time.time()

    return {
        "user_id": user_id,
        "recommendations": result,
        "response_time": f"{end-start:.4f} sec"
    }