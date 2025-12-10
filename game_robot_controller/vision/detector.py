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

    def detect(self, frame, debug_draw=False):
        """
        Detects the character in the frame.
        :param frame: The BGR image from screen capture.
        :param debug_draw: If True, draws the detection on the frame (in-place).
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

                    if debug_draw:
                        cv2.drawContours(frame, [largest_contour], -1, (0, 255, 0), 2)
                        cv2.circle(frame, (cx, cy), 7, (255, 255, 255), -1)
                        cv2.putText(frame, "Character (Color)", (cx - 20, cy - 20),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

                    return (cx, cy)

        return None


class TemplateDetector:
    def __init__(self, template_path, threshold=0.8):
        self.template = cv2.imread(template_path)
        if self.template is None:
            raise FileNotFoundError(f"Template image not found at {template_path}")

        self.h, self.w = self.template.shape[:2]
        self.threshold = threshold

    def detect(self, frame, debug_draw=False):
        """
        Detects the character using template matching.
        """
        # Convert to grayscale for matching (optional but often robust)
        # Here we try BGR matching first or just Grayscale.
        # Let's match in Color to distinguish better.

        res = cv2.matchTemplate(frame, self.template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

        if max_val >= self.threshold:
            top_left = max_loc
            cx = top_left[0] + self.w // 2
            cy = top_left[1] + self.h // 2

            if debug_draw:
                bottom_right = (top_left[0] + self.w, top_left[1] + self.h)
                cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)
                cv2.circle(frame, (cx, cy), 7, (255, 255, 255), -1)
                cv2.putText(frame, f"Character (Template: {max_val:.2f})", (cx - 20, cy - 20),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

            return (cx, cy)

        return None
