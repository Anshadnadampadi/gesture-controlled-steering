
import cv2
import time

from hand_tracker import HandTracker
from gesture_controller import GestureController
from keyboard_controller import KeyboardController

cap = cv2.VideoCapture(1)

tracker = HandTracker()
controller = GestureController()
keyboard = KeyboardController()

start_time = time.monotonic()
last_timestamp = -1

# Give yourself time to switch to the game
print("Switch to the racing game within 5 seconds")
time.sleep(5)

try:
    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        timestamp = max(
            last_timestamp + 1,
            int((time.monotonic() - start_time) * 1000)
        )

        last_timestamp = timestamp

        # Detect hands
        hands = tracker.detect(frame, timestamp)

        height, width, _ = frame.shape

        # Draw landmarks
        for hand in hands:
            for landmark in hand:

                x = int(landmark.x * width)
                y = int(landmark.y * height)

                cv2.circle(
                    frame, (x, y), 5,
                    (0, 255, 0), -1
                )

        # Calculate gestures
        steering, speed, angle, distance = (
            controller.calculate(hands, width, height)
        )

        # Control the racing game
        if len(hands) == 2:

            keyboard.update(steering, speed)

            p1 = (
                int(hands[0][0].x * width),
                int(hands[0][0].y * height)
            )

            p2 = (
                int(hands[1][0].x * width),
                int(hands[1][0].y * height)
            )

            cv2.line(frame, p1, p2, (255, 0, 0), 3)

        else:
            keyboard.release_all()

        # Display driving information
        labels = [
            f"Hands: {len(hands)}",
            f"Steering: {steering}",
            f"Speed: {speed}",
            f"Angle: {angle:.2f}",
            f"Distance: {distance:.2f}",
            f"Keys: {', '.join(sorted(keyboard.pressed_keys))}"
        ]

        for i, label in enumerate(labels):

            cv2.putText(
                frame,
                label,
                (20, 35 + i * 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Gesture Steering", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

except KeyboardInterrupt:
    print("Application stopped")

finally:
    keyboard.release_all()
    tracker.close()
    cap.release()
    cv2.destroyAllWindows()
