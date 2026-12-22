import gymnasium as gym
import argparse
from controllers import CartPoleController

def run_cartpole(env):
    print("Try to balance!")
    ctrl = CartPoleController()
    for episode in range(50):
        observation, info = env.reset()
        done = False
        action = 1
        prev_error = 0
        while not done:
            obs, reward, terminated, truncated, info = env.step(action)
            action = ctrl.next_action(obs)
            done = terminated or truncated

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
                        prog="PID stop",
                        description="Quick controls experiments in gym to refresh knowledge.")
    parser.add_argument("-e", "--env", default="CartPole-v1", help="provide name of gym env (default: %(default)s)")
    args = parser.parse_args()
    match args.env:
        case "CartPole-v1":
            env = gym.make(args.env, render_mode="human")
            run_cartpole(env)
        case "LunarLander-v3":
            env = gym.make(args.env, continuous=False, render_mode="human")
        case _:
            env = gym.make(args.env, render_mode="human")
            run_cartpole(env)
