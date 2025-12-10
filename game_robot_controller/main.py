from game_robot_controller.core.game_bot import GameBot
from game_robot_controller.control.dummy_arm import DummyArm

def main():
    # Initialize the mock arm (replace with RealArm when available)
    arm = DummyArm()

    # Initialize the bot
    # Target position is where we want the character to go (e.g. center of screen 960, 540)
    bot = GameBot(arm, target_position=(960, 540))

    try:
        bot.run()
    except KeyboardInterrupt:
        print("Stopping bot...")
        bot.stop()

if __name__ == "__main__":
    main()
