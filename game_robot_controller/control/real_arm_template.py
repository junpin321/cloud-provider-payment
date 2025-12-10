from .base_arm import BaseArm
import serial  # You might need to install pyserial
import time

class RealArm(BaseArm):
    def __init__(self, port='/dev/ttyUSB0', baudrate=115200):
        """
        Initialize the real robot arm connection.
        """
        try:
            self.ser = serial.Serial(port, baudrate, timeout=1)
            time.sleep(2)  # Wait for connection to settle
            print(f"Connected to robot arm on {port}")
        except Exception as e:
            print(f"Failed to connect to robot arm: {e}")
            self.ser = None

    def move_mouse(self, x, y):
        """
        sends a command to the robot arm to move to position (x, y).
        You need to implement the coordinate transformation here.
        """
        if self.ser and self.ser.is_open:
            # Example G-code style command
            # You must convert screen coordinates (pixels) to robot coordinates (mm)
            # This is just a placeholder formula
            robot_x = x * 0.1
            robot_y = y * 0.1

            command = f"G0 X{robot_x:.2f} Y{robot_y:.2f}\n"
            self.ser.write(command.encode('utf-8'))
            print(f"Sent: {command.strip()}")

    def click(self):
        """
        Sends a command to perform a click (e.g., lower Z axis or activate gripper).
        """
        if self.ser and self.ser.is_open:
            # Example: Move Z down then up
            self.ser.write(b"G0 Z0\n")  # Touch
            time.sleep(0.1)
            self.ser.write(b"G0 Z10\n") # Lift
            print("Sent: Click")

    def close(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
