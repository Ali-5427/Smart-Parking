# 🚗 Smart Parking OpenEnv 🅿️

## 📝 Overview
Smart Parking OpenEnv is a Reinforcement Learning environment and REST API for simulating and evaluating smart parking allocation strategies. It supports multiple constraints (EV, VIP, accessibility) and is compatible with OpenEnv standards for RL research and benchmarking.

## ✨ Features
- 🚙 Efficient parking slot allocation with real-world constraints
- 🟢 Multi-level tasks: Easy, Medium, Hard
- 🧩 Modular environment, task, and grading logic
- ⚡ REST API built with FastAPI
- 🤖 Ready for RL agent integration and benchmarking

## 📁 Directory Structure
```
├── env/         # Core environment logic (SmartParkingEnv, models, data)
├── tasks/       # Task definitions for different difficulty levels
├── graders/     # Grading logic for evaluating allocations
├── server/      # FastAPI app and endpoints
├── inference.py # Demo script for environment usage
├── openenv.yaml # OpenEnv task and environment metadata
├── requirements.txt / pyproject.toml # Dependencies
├── Dockerfile   # (Optional) Containerization
```

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Ali-5427/Smart-Parking.git
   cd Smart-Parking
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   # or
   pip install .
   ```
3. **Run the API server:**
   ```bash
   python server/app.py
   # or
   uvicorn server.app:app --host 0.0.0.0 --port 7860
   ```

## 🔌 API Endpoints

- `POST /reset`  
  ♻️ Resets the environment and returns the initial observation and task ID.
  - Response: `{ "message": "Environment reset successfully", "task_id": ... }`

- `POST /step`  
  🎯 Takes an action (JSON) and returns reward, done, task_id, and info.
  - Request: `{ "slot_id": <str>, "confirm": true, ... }`
  - Response: `{ "reward": <float>, "done": <bool>, "task_id": <str>, "info": {...} }`

- `GET /`  
  🩺 Health check endpoint.

## 🏆 Tasks & Grading

- 🟢 **Easy:** Basic slot allocation (size, covered, near exit)
- 🟡 **Medium:** Adds EV charging and VIP constraints
- 🔴 **Hard:** Adds accessibility and more complex logic

Each task has a corresponding grader in `graders/` that scores the allocation based on how well it matches the request's constraints.

## 🚀 Example Usage

**Python Demo:**
```python
from env.environment import SmartParkingEnv
from env.models import Action

env = SmartParkingEnv(task_type="easy")
obs = env.reset()
print("Initial State:", obs)

# Take an action (choose slot_id)
action = Action(slot_id=1)
obs, reward, done, info = env.step(action)
print("After Step:", obs, reward, done, info)
```

**API Demo (with curl):**
```bash
curl -X POST http://localhost:7860/reset
curl -X POST http://localhost:7860/step -H "Content-Type: application/json" -d '{"slot_id": "1", "confirm": true}'
```

## 📄 OpenEnv Metadata
See `openenv.yaml` for full task and environment metadata, including entry points and grading logic for each task.

## 🪪 License
MIT