import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
import uvicorn
from env.environment import SmartParkingEnv
from env.models import Action

app = FastAPI()

env = SmartParkingEnv()

@app.post("/reset")
def reset():
    obs = env.reset()
    return {
        "message": "Environment reset successfully",
        "task_id": obs.task_id
    }

@app.post("/step")
def step(action: dict):
    try:
        act = Action(**action)
    except Exception as e:
        return {"error": f"Invalid action: {str(e)}"}

    try:
        obs, reward, done, info = env.step(act)
        return {
            "reward": float(reward),
            "done": bool(done),
            "task_id": obs.task_id,
            "info": info if isinstance(info, dict) else {}
        }
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def home():
    return {"status": "Smart Parking OpenEnv running"}

def main():
    uvicorn.run(app, host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()
