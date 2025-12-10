# Game Robot Controller

This project implements a system to control a game character using a robot arm that moves the mouse. It uses Computer Vision to detect the character on the screen and calculates the necessary movements.

## Project Structure

- `vision/`: Contains modules for screen capturing and image processing.
  - `screen_capture.py`: Captures the game screen.
  - `detector.py`: Detects the character's position (currently configured for red objects).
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

1. **Configure Detection**:
   Edit `vision/detector.py` to match your character's appearance. The current implementation uses HSV color thresholding for red objects. You might want to switch to Template Matching or a neural network (like YOLO) for more complex characters.

2. **Configure Robot Arm**:
   Create a new class in `control/` (e.g., `real_arm.py`) that inherits from `BaseArm`. Implement the `move_mouse` and `click` methods using your robot arm's SDK or serial commands. Update `main.py` to use this new class instead of `DummyArm`.

3. **Run the Bot**:
   Run the project as a module from the parent directory:
   ```bash
   python3 -m game_robot_controller.main
   ```

   To run in mock mode (simulated character movement):
   ```bash
   python3 -m game_robot_controller.main --mock
   ```

   To enable debug recording (saves `debug_output.avi`):
   ```bash
   python3 -m game_robot_controller.main --debug
   ```

## Customization

- **Coordinate Mapping**: You may need to implement a coordinate transformation function to map screen pixels (0-1920, 0-1080) to your robot arm's coordinate system (e.g., millimeters).
- **Control Logic**: Edit `core/game_bot.py` to change how the bot decides to move (e.g., following a path, attacking enemies).
