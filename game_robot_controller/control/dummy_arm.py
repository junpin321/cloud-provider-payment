from .base_arm import BaseArm
import logging

class DummyArm(BaseArm):
    def __init__(self):
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger("DummyArm")

    def move_mouse(self, x, y):
        self.logger.info(f"Moving robot arm to position corresponding to screen ({x}, {y})")

    def click(self):
        self.logger.info("Clicking mouse with robot arm")
