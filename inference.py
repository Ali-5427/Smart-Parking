from env.environment import SmartParkingEnv
from env.models import Action


def run_demo():
    env = SmartParkingEnv()
    obs = env.reset()

    print("Initial State:", obs)

    # sample action (you can change slot_id)
    action = Action(slot_id=1)

    obs, reward, done, info = env.step(action)

    print("After Step:")
    print("Observation:", obs)
    print("Reward:", reward)
    print("Done:", done)
    print("Info:", info)


if __name__ == "__main__":
    run_demo()
