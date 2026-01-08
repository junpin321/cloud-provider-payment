# Game Robot Controller

This project implements a system to control a game character using a robot arm that moves the mouse. It uses Computer Vision to detect the character on the screen and calculates the necessary movements.

## Project Structure

- `vision/`: Contains modules for screen capturing and image processing.
  - `screen_capture.py`: Captures the game screen.
  - `detector.py`: Contains `CharacterDetector` (Color-based) and `TemplateDetector` (Image-based).
- `control/`: Contains modules for robot arm control.
  - `base_arm.py`: Abstract base class for robot arms.
  - `dummy_arm.py`: A mock implementation for testing without hardware.
- `core/`: Contains the main game logic.
  - `game_bot.py`: The main loop that ties vision and control together.
- `main.py`: The entry point of the application.

## Prerequisites

- Python 3.8+
- A robot arm capable of moving a mouse (or receiving coordinates).
- A game running on the primary monitor.

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. (Optional) Install hardware-specific libraries for your robot arm (e.g., `pyserial`).

## Usage

### 1. Run with Color Detection (Default)
By default, the bot detects red objects.
```bash
python3 -m game_robot_controller.main
```

### 2. Run with Template Matching (Recommended for Specific Characters)
If you have an image of your character (e.g., `character_template.png`), use:
```bash
python3 -m game_robot_controller.main --template character_template.png
```

### 3. Mock Mode (Simulation)
To test without a game or robot arm:
```bash
python3 -m game_robot_controller.main --mock
```

### 4. Debugging
To see what the bot sees (saves `debug_output.avi`):
```bash
python3 -m game_robot_controller.main --debug
```

## Customization

- **Coordinate Mapping**: You may need to implement a coordinate transformation function to map screen pixels (0-1920, 0-1080) to your robot arm's coordinate system (e.g., millimeters).
- **Control Logic**: Edit `core/game_bot.py` to change how the bot decides to move (e.g., following a path, attacking enemies).
