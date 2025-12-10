import time
import cv2
from ..vision.screen_capture import ScreenCapture
from ..vision.detector import CharacterDetector
from ..control.base_arm import BaseArm

class GameBot:
    def __init__(self, arm: BaseArm, detector=None, target_position=(500, 500), output_file=None):
        self.arm = arm
        self.capture = ScreenCapture()
        self.detector = detector if detector else CharacterDetector()
        self.target_position = target_position
        self.running = False
        self.output_file = output_file
        self.video_writer = None

    def run(self):
        self.running = True
        print(f"Starting Game Bot using {self.detector.__class__.__name__}...")

        while self.running:
            # 1. Capture screen
            frame = self.capture.capture()

            # Initialize video writer if needed
            if self.output_file and self.video_writer is None:
                height, width, _ = frame.shape
                fourcc = cv2.VideoWriter_fourcc(*'XVID')
                self.video_writer = cv2.VideoWriter(self.output_file, fourcc, 10.0, (width, height))

            # 2. Detect character (and draw debug info if recording)
            char_pos = self.detector.detect(frame, debug_draw=(self.output_file is not None))

            # Draw target position
            if self.output_file:
                cv2.circle(frame, self.target_position, 10, (255, 0, 0), 2)
                cv2.putText(frame, "Target", (self.target_position[0] - 20, self.target_position[1] - 20),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
                self.video_writer.write(frame)

            if char_pos:
                print(f"Character found at: {char_pos}")

                # 3. Logic: Determine movement direction
                dx = self.target_position[0] - char_pos[0]
                dy = self.target_position[1] - char_pos[1]

                # If the character is far from the target, move
                if abs(dx) > 20 or abs(dy) > 20:
                    print(f"Moving character to {self.target_position} (Delta: {dx}, {dy})")
                    self.arm.move_mouse(self.target_position[0], self.target_position[1])
                    self.arm.click()
                else:
                    print("Character is at target.")
            else:
                print("Character not found.")

            time.sleep(0.1)  # Loop rate

    def stop(self):
        self.running = False
        if self.video_writer:
            self.video_writer.release()
