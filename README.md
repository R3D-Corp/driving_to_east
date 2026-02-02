# 🏎️ Driving to East - Endless Runner

A Python-based arcade game developed using **Pygame**. This project started as a teaching tool for a friend to learn the basics of programming and evolved into a personal playground for testing game mechanics and Object-Oriented Programming (OOP).

*Developed as a productive escape during particularly long and boring lectures.*

## ✨ Features

- **Drift Mechanics:** Inspired by the "Shield" mechanic from classic Zelda titles. Press `Space` to drift—this changes your hitbox and protects you from damage at the cost of maneuverability.
- **Dynamic Enemy Spawning:** Enemies spawn across multiple lanes with randomized sprites and speeds.
- **Custom Event System:** A modular event handler (Pub/Sub pattern) to manage collisions and game states.
- **Score System:** Survival-based scoring that rewards long-distance driving.

## 🛠️ Technical Overview

This project focuses on clean **Object-Oriented Programming (OOP)**:
- **Encapsulation:** Distinct classes for `Player`, `Enemy`, `Projectile`, and `Event`.
- **Collision Handling:** A dedicated module for optimized rect-based collision detection.
- **State Management:** Handles transitions between gameplay, "Crash" states, and restarts.

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- Pygame

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/driving_to_east.git](https://github.com/YOUR_USERNAME/driving_to_east.git)
   ```
2. Create a virtual environment:
    ```
        python -m venv .venv
    ```
3. Activate the environment:
    - Windows `.\.venv\Scripts\Activate`
    - Linux/macOS `source .venv/bin/activate`

4. Install dependencies:
    ```bash
    pip install pygame
    ```
5. Run the game:
    ```bash
    python Main.py
    ```

## Controls
- Left/Right Arrows: change lanes.
- Spacebar: drift (Shield Mode).
- R: restart after a crash.
- ESC: Quit.

Created with passion by R3D