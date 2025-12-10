import time
from ..vision.screen_capture import ScreenCapture
from ..vision.detector import CharacterDetector
from ..control.base_arm import BaseArm

class GameBot:
    def __init__(self, arm: BaseArm, target_position=(500, 500)):
        self.arm = arm
        self.capture = ScreenCapture()
        self.detector = CharacterDetector()
        self.target_position = target_position  # E.g., center of screen or specific point
        self.running = False

    def run(self):
        self.running = True
        print("Starting Game Bot...")

        while self.running:
            # 1. Capture screen
            frame = self.capture.capture()

            # 2. Detect character
            char_pos = self.detector.detect(frame)

            if char_pos:
                print(f"Character found at: {char_pos}")

                # 3. Logic: Determine movement direction
                # Example: Move character towards target_position
                dx = self.target_position[0] - char_pos[0]
                dy = self.target_position[1] - char_pos[1]

                # If the character is far from the target, move
                if abs(dx) > 20 or abs(dy) > 20:
                    # Calculate new mouse position (simplified mapping)
                    # In a real scenario, you'd map screen coordinates to robot arm coordinates
                    # Here we just pass the target screen coordinates to the arm
                    # or relative movement.

                    # Assume we click where we want the character to go (RTS style)
                    # or drag the virtual joystick.

                    # For this example: Click at the target position to make character move there
                    self.arm.move_mouse(self.target_position[0], self.target_position[1])
                    self.arm.click()
                else:
                    print("Character is at target.")
            else:
                print("Character not found.")

            time.sleep(0.1)  # Loop rate

    def stop(self):
        self.running = False
