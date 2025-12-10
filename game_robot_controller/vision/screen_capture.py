import numpy as np
import cv2
try:
    import mss
except ImportError:
    mss = None

class ScreenCapture:
    def __init__(self, region=None, mock=False):
        """
        Initialize the screen capture.
        :param region: Tuple (top, left, width, height) of the region to capture.
                       If None, captures the primary monitor.
        :param mock: If True, operates in mock mode returning generated images.
        """
        self.mock = mock
        if not self.mock:
            try:
                self.sct = mss.mss()
                if region:
                    self.monitor = {
                        "top": region[0],
                        "left": region[1],
                        "width": region[2],
                        "height": region[3]
                    }
                else:
                    self.monitor = self.sct.monitors[1]  # Primary monitor
            except Exception as e:
                print(f"Failed to initialize mss (likely no display): {e}")
                print("Falling back to mock mode.")
                self.mock = True

    def capture(self):
        """
        Captures the screen and returns a frame.
        :return: Numpy array representing the image (BGR format for OpenCV).
        """
        if self.mock:
            # Return a black image with a moving red square for testing
            img = np.zeros((1080, 1920, 3), dtype=np.uint8)
            # Simulate a character moving
            import time
            t = time.time()
            x = int(500 + 400 * np.sin(t))
            y = int(500 + 400 * np.cos(t))

            # Draw a red rectangle (the "character")
            cv2.rectangle(img, (x, y), (x+50, y+50), (0, 0, 255), -1)
            return img

        screenshot = self.sct.grab(self.monitor)
        img = np.array(screenshot)

        # Convert BGRA to BGR
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img
