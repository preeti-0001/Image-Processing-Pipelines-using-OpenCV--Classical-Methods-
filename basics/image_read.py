import cv2
import numpy as np

def label(img, text):
    out = img.copy()
    cv2.rectangle(out, (0, 0), (out.shape[1], 40), (0, 0, 0), -1)
    cv2.putText(out, text, (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                (0, 255, 0), 2, cv2.LINE_AA)
    return out

def add_salt_pepper_noise(image, amount=0.02, salt_vs_pepper=0.5):
    noisy = image.copy()

    total_pixels = image.size
    num_salt = int(total_pixels * amount * salt_vs_pepper)
    num_pepper = int(total_pixels * amount * (1 - salt_vs_pepper))

    # Salt (white pixels)
    coords = tuple(np.random.randint(0, i, num_salt) for i in image.shape[:2])
    noisy[coords] = 255

    # Pepper (black pixels)
    coords = tuple(np.random.randint(0, i, num_pepper) for i in image.shape[:2])
    noisy[coords] = 0

    return noisy


# load image
image = cv2.imread("basics/image.jpg")
if image is None:
    raise ValueError("Image not found")

# resize
scale = 1
h, w = image.shape[:2]
image = cv2.resize(image, (w // scale, h // scale))

# --- grayscale pipeline ---
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray_eq = cv2.equalizeHist(gray)
edges = cv2.Canny(gray, 100, 200)

gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
gray_eq_bgr = cv2.cvtColor(gray_eq, cv2.COLOR_GRAY2BGR)
edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

# --- color pipeline ---
blur_color = cv2.GaussianBlur(image, (9, 9), 0)

lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
l, a, b = cv2.split(lab)
l = cv2.equalizeHist(l)
color_eq = cv2.merge((l, a, b))
color_eq = cv2.cvtColor(color_eq, cv2.COLOR_LAB2BGR)

# --- stack with labels ---
top = np.hstack((label(image, "Original"),
                 label(gray_bgr, "Grayscale")))

middle = np.hstack((label(edges_bgr, "Edges"),
                    label(blur_color, "Blur")))

bottom = np.hstack((label(color_eq, "Color Equalized"),
                    label(gray_eq_bgr, "Gray Equalized")))

comparison = np.vstack((top, middle, bottom))



print("shape", gray.shape)
print("intensity at pixel (100,100)", gray[100,100])
print("size", gray.size)
print("min gray", gray.min())
print("max gray", gray.max())

print("Color shape", image.shape)
print("Color intensity at pixel (100,100)", image[100,100])
print("Color size", image.size)
print("min color B, G, R ::", image[:,:,0].min(),  image[:,:,1].min(),  image[:,:,2].min())
print("max color B, G, R ::", image[:,:,0].max(),  image[:,:,1].max(),  image[:,:,2].max())

# show
# cv2.imshow("Comparison", comparison)

noisy = add_salt_pepper_noise(image, amount=0.03)
b,g,r = cv2.split(image)


# Add noise 
noise = np.random.randint

cv2.imshow("Original", image)
cv2.imshow("Red", b)
cv2.imshow("Blue", g)
cv2.imshow("Green", r)
cv2.imshow("Salt & Pepper", noisy)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.waitKey(0)
cv2.destroyAllWindows()
