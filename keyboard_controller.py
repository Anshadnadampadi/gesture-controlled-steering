
import pyautogui


class KeyboardController:

    def __init__(self):
        self.pressed_keys = set()
        pyautogui.PAUSE = 0.01

    def update(self, steering, speed):

        required_keys = set()

        # Steering controls
        if steering == "LEFT":
            required_keys.add("a")

        elif steering == "RIGHT":
            required_keys.add("d")

        # Speed controls
        if speed == "ACCELERATE":
            required_keys.add("w")

        elif speed == "BRAKE":
            required_keys.add("s")

        # Release unnecessary keys
        for key in self.pressed_keys - required_keys:
            pyautogui.keyUp(key)
            self.pressed_keys.discard(key)

        # Press newly required keys
        for key in required_keys - self.pressed_keys:
            pyautogui.keyDown(key)
            self.pressed_keys.add(key)

    def release_all(self):

        for key in list(self.pressed_keys):
            pyautogui.keyUp(key)
            self.pressed_keys.discard(key)
