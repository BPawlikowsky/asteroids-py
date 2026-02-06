# Asteroids Game (Boot.dev Python Course Project)

This project is a simple implementation of the classic Asteroids game, created as part of a **Boot.dev** course focused on **Python**.

## Features

*   **Pygame-Based Engine:** The game uses Pygame for the main loop, rendering, and input handling, with time-based movement calculations for frame-rate independence.
*   **Player Control:** Navigate the ship with acceleration/thrust and rotation (W, A, D keys).
*   **Shooting:** Fire shots using the SPACE bar, complete with a firing cooldown and sound effect.
*   **World Wrapping:** Both the player ship and asteroids wrap around the screen edges.
*   **Asteroid Spawning:** Continuous management and random spawning of asteroids from the screen edges.
*   **Collision Detection and Scoring:**
    *   Shots hitting asteroids grant 10 points.
    *   Asteroids split into two smaller, faster pieces when hit.
    *   Collision with an asteroid results in a "Game Over."


## Running the Game

Assuming you have Python and all necessary dependencies installed (as per the Boot.dev course instructions):

1. **Navigate to the project directory.**
2. **Execute the main file:**
   ```bash
   python3 main.py
   ```

## About Boot.dev

This project was developed while studying the **Boot.dev Python** curriculum, designed to teach computer science principles through hands-on projects.
