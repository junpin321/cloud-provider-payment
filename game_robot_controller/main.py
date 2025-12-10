import argparse
import sys
import os

# Ensure the package is in the path if run directly (though running as module is preferred)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game_robot_controller.core.game_bot import GameBot
from game_robot_controller.control.dummy_arm import DummyArm
# from game_robot_controller.control.real_arm import RealArm  # Uncomment when ready

def main():
    parser = argparse.ArgumentParser(description="Game Robot Controller")
    parser.add_argument('--mock', action='store_true', help="Run in mock mode with simulated screen input")
    parser.add_argument('--debug', action='store_true', help="Enable debug recording to 'debug_output.avi'")
    args = parser.parse_args()

    # Initialize the mock arm (replace with RealArm when available)
    arm = DummyArm()

    output_file = 'debug_output.avi' if args.debug else None

    # Initialize the bot
    # Target position is where we want the character to go (e.g. center of screen 960, 540)
    bot = GameBot(arm, target_position=(960, 540), output_file=output_file)

    # Configure mock mode if requested
    if args.mock:
        print("Running in MOCK mode.")
        bot.capture.mock = True

    try:
        bot.run()
    except KeyboardInterrupt:
        print("Stopping bot...")
        bot.stop()

if __name__ == "__main__":
    main()
