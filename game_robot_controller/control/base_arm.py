from abc import ABC, abstractmethod

class BaseArm(ABC):
    @abstractmethod
    def move_mouse(self, x, y):
        """
        Moves the mouse cursor to the specified screen coordinates using the robot arm.
        :param x: Target X coordinate on screen.
        :param y: Target Y coordinate on screen.
        """
        pass

    @abstractmethod
    def click(self):
        """
        Performs a mouse click using the robot arm.
        """
        pass
