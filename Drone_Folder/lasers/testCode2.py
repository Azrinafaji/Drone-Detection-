import cv2
import numpy as np
import time

def detect_laser_point(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask1 = cv2.inRange(hsv, (0, 100, 100), (10, 255, 255))
    mask2 = cv2.inRange(hsv, (160, 100, 100), (180, 255, 255))
    mask = cv2.bitwise_or(mask1, mask2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    laser_point = None
    max_brightness = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if 2 < area < 100:
            M = cv2.moments(cnt)
            if M['m00'] > 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
                brightness = frame[cy, cx][2]
                if brightness > max_brightness:
                    max_brightness = brightness
                    laser_point = (cx, cy)
    return laser_point, mask

def dummy_target_detection(frame):
    # Replace with YOLO or Haarcascade for real detection
    height, width = frame.shape[:2]
    box = (width // 3, height // 3, width // 3, height // 3)  # x, y, w, h
    return box

def evaluate_shot(laser_point, box):
    x, y, w, h = box
    tx, ty = x + w // 2, y + h // 2
    if laser_point is None:
        return "NO LASER", None

    lx, ly = laser_point
    dist = np.linalg.norm([lx - tx, ly - ty])

    if x <= lx <= x + w and y <= ly <= y + h:
        return "HIT", dist
    elif dist < 50:
        return "NEAR MISS", dist
    else:
        return "MISS", dist

# Video capture
cap = cv2.VideoCapture(0)
frame_id = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_id += 1
    timestamp = time.time()

    # Detect drone or target object (simplified box)
    box = dummy_target_detection(frame)
    x, y, w, h = box
    cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 255, 0), 2)

    # Detect laser
    laser_point, mask = detect_laser_point(frame)
    if laser_point:
        cv2.circle(frame, laser_point, 5, (0, 255, 0), -1)

    # Evaluate
    status, distance = evaluate_shot(laser_point, box)
    cv2.putText(frame, f"Shot: {status} | Dist: {int(distance) if distance else '-'}px",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    # Save data
    if laser_point:
        print(f"[Frame {frame_id}] Time: {timestamp:.2f}, Point: {laser_point}, Status: {status}, Distance: {distance:.2f}")

    cv2.imshow("Laser Targeting", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
