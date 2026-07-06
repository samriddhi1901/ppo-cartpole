import gymnasium as gym
from stable_baselines3 import PPO
import numpy as np

# Load environment
env = gym.make("CartPole-v1")

# Load trained model
model = PPO.load("ppo_model")

episodes = 100
scores = []

for ep in range(episodes):
    obs, _ = env.reset()
    done = False
    total_reward = 0

    while not done:
        action, _ = model.predict(obs)
        obs, reward, terminated, truncated, _ = env.step(action)

        done = terminated or truncated
        total_reward += reward

    scores.append(total_reward)

env.close()

print("Average Reward:", np.mean(scores))

# Save report
with open("evaluation_report.txt", "w") as f:
    f.write(f"Average Reward over {episodes} episodes: {np.mean(scores)}\n")