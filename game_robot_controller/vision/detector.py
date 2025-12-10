import cv2
import numpy as np

class CharacterDetector:
    def __init__(self):
        # Example: Detect a red character
        # In a real scenario, you might use Template Matching or YOLO
        # These ranges should be calibrated for the specific game
        self.lower_color = np.array([0, 120, 70])
        self.upper_color = np.array([10, 255, 255])
        self.lower_color2 = np.array([170, 120, 70])
        self.upper_color2 = np.array([180, 255, 255])

    def detect(self, frame):
        """
        Detects the character in the frame.
        :param frame: The BGR image from screen capture.
        :return: (x, y) center coordinates of the character, or None if not found.
        """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Mask for red color (wraps around 180 in HSV)
        mask1 = cv2.inRange(hsv, self.lower_color, self.upper_color)
        mask2 = cv2.inRange(hsv, self.lower_color2, self.upper_color2)
        mask = mask1 + mask2

        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        if contours:
            # Assume the largest red object is the character
            largest_contour = max(contours, key=cv2.contourArea)
            if cv2.contourArea(largest_contour) > 100:  # Filter noise
                M = cv2.moments(largest_contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    return (cx, cy)

        return None
