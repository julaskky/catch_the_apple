# 🍎 Catch the Apple

**Catch the Apple** is a colourful 2D arcade game developed using **Python and Pygame**. Players control a basket to catch falling fruits, earn points, and avoid dangerous objects such as bombs. As the game progresses, objects fall faster, increasing the challenge and testing the player's reflexes and accuracy.

The project demonstrates practical Python game development, including sprite-based graphics, keyboard input handling, collision detection, score management, game states, and progressively increasing difficulty.

## 🎮 Game Overview

The objective is simple: catch as many falling fruits as possible while avoiding bombs and keeping your lives.

Move the basket horizontally across the screen to collect fruits. Each successful catch increases your score, while missing objects or hitting dangerous items can cost you lives.

The game becomes progressively more challenging as the player's score increases.

## ✨ Features

- **Interactive Gameplay:** Control a basket to catch falling fruits.
- **Multiple Falling Objects:** Different fruits provide opportunities to earn points.
- **Bomb Avoidance:** Avoid dangerous objects to protect your remaining lives.
- **Score Tracking:** Earn points by successfully catching fruits.
- **Lives System:** Monitor your remaining chances throughout the game.
- **Progressive Difficulty:** Increasing game speed creates a greater challenge.
- **Main Menu:** Start the game from an interactive menu.
- **Pause and Resume:** Pause gameplay and continue when ready.
- **Game Over Screen:** Displays the final game state and provides an opportunity to restart.
- **Custom Graphics:** Uses custom-generated visual assets and PNG sprites.
- **Keyboard Controls:** Simple and accessible controls.

## 🖼️ Game Assets

The game uses custom PNG graphics for its visual elements, including:

- Game background
- Player basket
- Falling fruits
- Bombs
- Hearts and life indicators
- Buttons and interface elements
- Game panels and visual effects

All required image assets are stored in the `assets/` directory.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pygame | Game engine, graphics, input handling and game loop |
| Pillow | Image processing and sprite extraction |
| PNG | Game graphics and sprite assets |
| Git | Version control |
| GitHub | Source code hosting |

## 📋 Requirements

Before running the game, ensure that you have:

- Python 3.10 or later
- pip (Python package installer)
- Git (optional, for cloning the repository)

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/julaskky/catch_the_apple.git
```

### 2. Navigate to the Project Directory

```bash
cd catch_the_apple
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Game

```bash
python main.py
```

## 🕹️ Game Controls

| Key | Action |
|---|---|
| Left Arrow | Move basket left |
| Right Arrow | Move basket right |
| Space / Enter | Start or select, where supported |
| P | Pause or resume |
| Escape | Pause or return, depending on the current screen |
| R | Restart, where supported |
| Close Window | Exit the game |

*Note: Controls may vary slightly depending on the current game screen and implementation.*

## 📁 Project Structure

```text
catch_the_apple/
│
├── assets/
│   ├── background.png
│   ├── basket.png
│   ├── apple.png
│   ├── bomb.png
│   └── ...
│
├── main.py
├── extract_assets.py
├── requirements.txt
├── .gitignore
└── README.md
```

*The actual filenames inside `assets/` may differ depending on the extracted graphics.*

## 📦 Dependencies

The project uses the following Python libraries:

- `pygame` – for game development and rendering.
- `Pillow` – for image processing and sprite extraction.

Install them using:

```bash
pip install pygame Pillow
```

## 🧠 Learning Objectives

This project provides practical experience with:

1. Python programming and object-oriented development.
2. 2D game development using Pygame.
3. Sprite loading and asset management.
4. Keyboard event handling.
5. Collision detection.
6. Random object generation.
7. Game loops and frame-rate management.
8. Score and lives management.
9. Game-state transitions.
10. Progressive difficulty implementation.

## 🔮 Future Improvements

Potential future enhancements include:

- Animated fruit and character sprites.
- Particle effects and screen-shake animations.
- Sound effects and background music.
- High-score tracking and persistent leaderboards.
- Multiple difficulty levels.
- Additional fruit types and special bonuses.
- Mobile-friendly controls.
- Improved visual effects and gameplay transitions.

## 🤝 Contributions

Contributions, suggestions, bug reports, and feature requests are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Commit your changes.
5. Submit a pull request.

## 📄 License

This project is open-source. A license has not yet been specified. Please check the repository for licensing information before redistributing or modifying the project.

## 👨‍💻 Author

**Dr. Julius Olaniyan**

- GitHub: [@julaskky](https://github.com/julaskky)
- Project Repository: [Catch the Apple](https://github.com/julaskky/catch_the_apple)

---

⭐ If you find this project interesting, consider giving the repository a star on GitHub!

**Catch the Apple — Catch the fruits, avoid the bombs, and beat your high score!** 🍎
