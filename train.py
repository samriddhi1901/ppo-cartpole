import gymnasium as gym
from stable_baselines3 import PPO

# Create environment
env = gym.make("CartPole-v1")

# Define PPO model
model = PPO(
    "MlpPolicy",
    env,
    verbose=1
)

# Train model
model.learn(total_timesteps=50000)

# Save model
model.save("ppo_model")

env.close()

print("Training completed and model saved!")