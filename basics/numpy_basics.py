import cv2
import numpy as np
import matplotlib.pyplot as plt

image_black = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.imshow("Black Image", image_black)


image_blue = np.zeros((400, 600, 3), dtype=np.uint8)
image_blue[:, :, 0] = 255
cv2.imshow("Blue Image", image_blue)
# b = 0, g = 1,  r=2

image_white = np.ones((400, 600, 3), dtype=np.uint8) * 255

cv2.imshow("White Image", image_white)

gradient_image = np.zeros((256, 256, 3), dtype=np.uint8)
for i in range(256):
    gradient_image[:, i, 1] = i

cv2.imshow("Gradient Image", gradient_image)

img = np.zeros((600, 600), dtype=np.uint8)

image_blue = np.zeros((400, 600, 3), dtype=np.uint8)
image_blue[:, :, 0] = 255
# plt.imshow(cv2.cvtColor(image_green, cv2.COLOR_BGR2RGB))
img = image_blue[:, :, ::-1]
plt.imshow(img)
plt.title("Blue Image")
plt.show()

img[:, :300] = 0
img[:, 300:] = 255

cv2.imshow("2 Side Image", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
