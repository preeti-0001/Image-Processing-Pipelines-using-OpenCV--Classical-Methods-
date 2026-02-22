import cv2
import numpy as np

canvas = np.zeros((500, 400, 3), dtype=np.uint8)

# Head
cv2.rectangle(canvas, (140, 40), (260, 140), (200, 200, 200), -1)
cv2.circle(canvas, (170, 80), 10, (0, 0, 0), -1)
cv2.circle(canvas, (230, 80), 10, (0, 0, 0), -1)
cv2.rectangle(canvas, (180, 105), (220, 115), (0, 0, 255), -1)

# Antenna
cv2.line(canvas, (200, 40), (200, 10), (255, 255, 255), 3)
cv2.circle(canvas, (200, 5), 5, (0, 255, 255), -1)

# Body
cv2.rectangle(canvas, (130, 150), (270, 280), (150, 150, 255), -1)

# Arms
cv2.rectangle(canvas, (80, 170), (130, 200), (255, 200, 150), -1)
cv2.rectangle(canvas, (270, 170), (320, 200), (255, 200, 150), -1)

# Legs
cv2.rectangle(canvas, (160, 280), (190, 360), (200, 255, 200), -1)
cv2.rectangle(canvas, (210, 280), (240, 360), (200, 255, 200), -1)

# Label
cv2.putText(canvas, "ROBOT", (135, 420),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

cv2.imshow("Robot", canvas)

cv2.imwrite("Robot.jpg",canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
