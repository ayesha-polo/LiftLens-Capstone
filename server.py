from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# This allows your Wix site to talk to your MacBook Air
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initial stats for your Gym App
latest_stats = {"score": 0, "status": "Waiting for Camera...", "risk": "None"}

@app.get("/stats")
async def get_stats():
    return latest_stats

@app.post("/update")
async def update_stats(score: int, status: str, risk: str):
    global latest_stats
    latest_stats = {"score": score, "status": status, "risk": risk}
    return {"message": "Data Received"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
