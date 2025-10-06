# 🎯 SCT_SD_2 – Task 02: Number Guessing Game (GUI)

This repository contains the solution for **Task 02** of my **Software Development Internship** at **SkillCraft Technologies**.  

The goal of this task was to **build a program that generates a random number and challenges the user to guess it**, with an interactive GUI interface using **Python’s Tkinter library**.

---

## 📌 Task Description
- Generate a random number based on selected difficulty.
- Prompt the user to guess the number.
- Compare the input to the generated number.
- Provide feedback — *“Too High”, “Too Low”*, or *“Correct”*.
- Keep track of number of attempts.
- Allow resetting the game and replaying.

---

## 🚀 Features

### 🧠 Game Logic
- Random number generation with difficulty levels:
  - 🟢 Easy → 1–20  
  - 🟡 Medium → 1–50  
  - 🔴 Hard → 1–100  
- Intelligent feedback on each guess.
- Attempt counter visible on screen.

### 💻 GUI Features
- Built using **Tkinter** and **ttk widgets** for a modern look.  
- Interactive design with colored feedback:
  - Orange for hints  
  - Red for invalid inputs  
  - Green for correct guess  
- Difficulty selection dropdown.  
- Buttons to start, check, and reset game.  
- Popup messages for results and errors.  

---

Example layout:
- 🎮 Game window on start  
- 💡 User guessing in progress  
- ✅ Success message after correct guess  

---

## 🧩 Installation & Usage

1. **Clone this repository:**
   ```bash
   git clone https://github.com/YourUsername/SCT_SD_2.git
   cd SCT_SD_2
