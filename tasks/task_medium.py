from env.environment import SmartParkingEnv


def create_medium_env():
    return SmartParkingEnv(task_type="medium")
