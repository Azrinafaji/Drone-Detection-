import cv2
import numpy as np

# Open the camera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale or HSV to isolate the laser
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define color range of laser (e.g., red laser)
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([10, 255, 255])

    # Threshold the HSV image to get only red colors
    mask = cv2.inRange(hsv, lower_red, upper_red)

    # Find contours or bright spot
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        # Get center of the contour (laser dot)
        M = cv2.moments(cnt)
        if M['m00'] > 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
            print("Laser Point Detected at:", cx, cy)

            # Draw the dot
            cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)

    # Show the result
    cv2.imshow("Laser Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
