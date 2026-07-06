
# 🧠 PPO CartPole Reinforcement Learning Project

This project implements **Proximal Policy Optimization (PPO)** using the Stable-Baselines3 library to solve the classic **CartPole-v1** environment from Gymnasium.

The goal is to train an agent that learns to balance a pole on a moving cart through reinforcement learning.

---

## 🚀 Project Overview

- Algorithm: PPO (Proximal Policy Optimization)
- Environment: CartPole-v1 (Gymnasium)
- Library: Stable-Baselines3
- Language: Python

The agent learns through trial and error by maximizing cumulative rewards.

---

## 📁 Project Structure


ppo-cartpole/
│── train.py # Train PPO agent
│── evaluate.py # Evaluate trained model (100 episodes)
│── test.py # Live rendering of trained agent
│── ppo_model.zip # Saved trained model
│── evaluation_report.txt
│── README.md


---

## ⚙️ Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows

Install dependencies:

pip install gymnasium
pip install "stable-baselines3[extra]"
pip install matplotlib torch
▶️ How to Run
1️⃣ Train the model
python train.py

This trains the PPO agent and saves the model as:

ppo_model.zip
2️⃣ Evaluate the model
python evaluate.py

Runs 100 test episodes and generates:

evaluation_report.txt
3️⃣ Watch the trained agent
python test.py

Opens a live window showing the agent balancing the pole.

📊 Results
The PPO agent typically achieves an average reward of 400–500
CartPole-v1 is considered solved at 475+ average reward
🧠 Key Learning
Reinforcement Learning basics
Policy optimization using PPO
Gymnasium environment interaction
Model training and evaluation workflow
📌 Requirements
Python 3.10+
Gymnasium
Stable-Baselines3
PyTorch
Matplotlib
👩‍💻 Author

Samriddhi Shrivastava

⭐ Future Improvements
Add TensorBoard logging
Compare PPO vs DQN
Save training graphs
Record gameplay GIF
Hyperparameter tuning

---

# 💡 AFTER YOU ADD IT

Run:

```bash
git add README.md
git commit -m "Add professional README"
git push origin main
