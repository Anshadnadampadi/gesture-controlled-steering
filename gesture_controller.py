
import math


class GestureController:

    def __init__(self):
        self.steering_threshold = 15
        self.acceleration_threshold = 0.45
        self.brake_threshold = 0.25

    def calculate(self, hands, width, height):

        if len(hands) != 2:
            return "NONE", "NONE", 0, 0

        # Get wrist landmarks
        wrist1 = hands[0][0]
        wrist2 = hands[1][0]

        # Convert normalized coordinates to pixels
        points = [
            (wrist1.x * width, wrist1.y * height),
            (wrist2.x * width, wrist2.y * height)
        ]

        # Sort hands from left to right
        points.sort(key=lambda point: point[0])

        x1, y1 = points[0]
        x2, y2 = points[1]

        dx = x2 - x1
        dy = y2 - y1

        # Calculate steering angle
        angle = math.degrees(math.atan2(dy, dx))

        # Calculate normalized distance
        distance = math.hypot(dx, dy) / width

        # Steering decision
        if angle < -self.steering_threshold:
            steering = "LEFT"

        elif angle > self.steering_threshold:
            steering = "RIGHT"

        else:
            steering = "STRAIGHT"

        # Speed decision
        if distance > self.acceleration_threshold:
            speed = "ACCELERATE"

        elif distance < self.brake_threshold:
            speed = "BRAKE"

        else:
            speed = "COAST"

        return steering, speed, angle, distance
