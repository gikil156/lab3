import cv2 as cv
import numpy as np

# Mở video
cap = cv.VideoCapture('video.mp4')

while True:

    # Đọc frame
    ret, frame = cap.read()

    # Nếu hết video thì dừng
    if not ret:
        break

    # Chuyển BGR sang HSV
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    # ======================
    # BLUE
    # ======================
    lower_blue = np.array([110, 50, 50])
    upper_blue = np.array([130, 255, 255])

    mask_blue = cv.inRange(hsv, lower_blue, upper_blue)

    # ======================
    # GREEN
    # ======================
    lower_green = np.array([40, 50, 50])
    upper_green = np.array([80, 255, 255])

    mask_green = cv.inRange(hsv, lower_green, upper_green)

    # ======================
    # RED
    # ======================
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    mask_red1 = cv.inRange(hsv, lower_red1, upper_red1)
    mask_red2 = cv.inRange(hsv, lower_red2, upper_red2)

    mask_red = mask_red1 + mask_red2

    # Gộp tất cả mask
    final_mask = mask_blue + mask_green + mask_red

    # Áp dụng mask
    result = cv.bitwise_and(frame, frame, mask=final_mask)

    # Hiển thị
    cv.imshow("Original Video", frame)
    cv.imshow("Mask", final_mask)
    cv.imshow("Detected Colors", result)

    # ESC để thoát
    key = cv.waitKey(30)

    if key == 27:
        break

# Giải phóng bộ nhớ
cap.release()
cv.destroyAllWindows()