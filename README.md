# 🐍 Snake Game

A classic Snake Game developed using **Python and Pygame**. Control the snake, eat food, increase your score, and try to survive without hitting the walls or yourself!

## ✨ Features

- Real-time snake movement.
- Arrow key controls (Up, Down, Left, Right).
- Random food generation.
- Snake grows by one cell after eating food.
- Score increases with every food item eaten.
- Food never appears on the snake's body.
- Prevention of direct reverse movement.
- Wall collision detection.
- Self-collision detection.
- Game Over screen displaying the final score.
- Restart option to play again.
- Fixed game speed of 10 FPS.

## 🛠️ Technologies Used

- Python 3.12
- Pygame 2.6.1

## 📁 Project Structure

```text
Snake-Game/
│
├── main.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── gameplay.png
    └── game_over.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zalak1966/Snake-Game.git
```

### 2. Open the project folder

```bash
cd Snake-Game
```

### 3. Create a virtual environment (optional)

```bash
py -3.12 -m venv .venv
```

### 4. Activate the virtual environment

For Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the game

```bash
python main.py
```

## 🎮 Game Controls

| Key | Action |
|---|---|
| ↑ Up Arrow | Move Up |
| ↓ Down Arrow | Move Down |
| ← Left Arrow | Move Left |
| → Right Arrow | Move Right |
| R | Restart Game |
| ESC | Exit Game |

## 🕹️ How to Play

1. Start the game using `python main.py`.
2. Control the snake using the arrow keys.
3. Eat the red food to increase your score.
4. The snake grows by one cell every time it eats food.
5. Avoid hitting the game boundaries.
6. Avoid colliding with the snake's own body.
7. The game ends when a collision occurs.
8. Press `R` to restart the game.

## 📸 Screenshots

### Gameplay

![Snake Game Gameplay](screenshots/gameplay.png)

### Game Over

![Snake Game Game Over](screenshots/game_over.png)

## 🎥 Gameplay Video

Watch the Snake Game gameplay recording:

[Click Here to Watch Gameplay](https://drive.google.com/file/d/1WQ1bot0UCN0FHaeSc8Fg4ksQZdrOqBw3/view?usp=drive_link)

*Note: Replace the placeholder with your Google Drive video link.*

## 👩‍💻 Author

**Zalak Patel**

GitHub: [zalak1966](https://github.com/zalak1966)

---

⭐ If you like this project, consider giving the repository a star!