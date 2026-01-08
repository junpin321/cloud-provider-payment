import argparse
import sys
import os

# Ensure the package is in the path if run directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game_robot_controller.core.game_bot import GameBot
from game_robot_controller.control.dummy_arm import DummyArm
from game_robot_controller.vision.detector import CharacterDetector, TemplateDetector

def main():
    parser = argparse.ArgumentParser(description="Game Robot Controller")
    parser.add_argument('--mock', action='store_true', help="Run in mock mode with simulated screen input")
    parser.add_argument('--debug', action='store_true', help="Enable debug recording to 'debug_output.avi'")
    parser.add_argument('--template', type=str, help="Path to character template image for Template Matching detection")
    args = parser.parse_args()

    # Initialize the mock arm (replace with RealArm when available)
    arm = DummyArm()

    # Initialize detector
    if args.template:
        try:
            detector = TemplateDetector(args.template)
            print(f"Using TemplateDetector with template: {args.template}")
        except FileNotFoundError as e:
            print(e)
            sys.exit(1)
    else:
        detector = CharacterDetector()
        print("Using default Color-based CharacterDetector (Red)")

    output_file = 'debug_output.avi' if args.debug else None

    # Initialize the bot
    bot = GameBot(arm, detector=detector, target_position=(960, 540), output_file=output_file)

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
