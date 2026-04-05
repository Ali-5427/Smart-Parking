from env.environment import SmartParkingEnv


def create_hard_env():
    return SmartParkingEnv(task_type="hard")
