# Smart Parking OpenEnv

## Overview
This project implements a Smart Parking Allocation system using an OpenEnv-compatible Reinforcement Learning environment.

## Features
- Efficient parking slot allocation
- Supports constraints like EV, VIP, accessibility
- Multi-level tasks (Easy, Medium, Hard)
- REST API using FastAPI

## Project Structure
- env/ → core environment logic
- tasks/ → task definitions
- graders/ → evaluation logic
- server/ → API endpoints

## Run Locally

```bash
python server/app.py