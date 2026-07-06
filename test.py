import gymnasium as gym
from stable_baselines3 import PPO
import time

# Create environment with rendering
env = gym.make("CartPole-v1", render_mode="human")

# Load model
model = PPO.load("ppo_model")

obs, _ = env.reset()

while True:
    action, _ = model.predict(obs)
    obs, reward, terminated, truncated, _ = env.step(action)

    time.sleep(0.02)

    if terminated or truncated:
        obs, _ = env.reset()