import cv2
import numpy as np

# Start webcam
cap = cv2.VideoCapture(0)

# Set high resolution for finer details
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(frame, (7, 7), 0)

    # Convert to HSV
    hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

    # Red has two HSV ranges (low and high)
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    # Combine masks
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)

    # Morphology to remove small noise
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    best_laser = None
    max_brightness = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 3 or area > 100:  # eliminate too small or large spots
            continue

        # Mask the detected region to check brightness
        mask_roi = np.zeros_like(mask)
        cv2.drawContours(mask_roi, [cnt], -1, 255, -1)
        mean_val = cv2.mean(frame, mask=mask_roi)

        brightness = mean_val[2]  # Use R channel
        if brightness > max_brightness:
            max_brightness = brightness
            best_laser = cnt

    if best_laser is not None:
        M = cv2.moments(best_laser)
        if M['m00'] > 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])

            print(f"✅ Laser Detected at: ({cx}, {cy}) | Brightness: {int(max_brightness)}")
            cv2.circle(frame, (cx, cy), 6, (0, 255, 0), -1)
            cv2.putText(frame, f"Laser ({cx},{cy})", (cx + 10, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    cv2.imshow("Laser Detection", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
