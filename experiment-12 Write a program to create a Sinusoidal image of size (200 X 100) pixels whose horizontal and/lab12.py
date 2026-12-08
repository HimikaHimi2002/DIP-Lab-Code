import cv2
import numpy as np

rows, cols = (200, 300)

x = np.arange(cols)
y = np.arange(rows)

X, Y = np.meshgrid(x, y)

freq = 10

# Generating sinusoidal pattern

sinusoid = 127.5 + 127.5 * np.sin(2 * np.pi * freq * (X + Y) / cols)

# Converting to uint8 (grayscale image)

sinusoid = sinusoid.astype(np.uint8)

# Display image with fixed window size

cv2.namedWindow("Sinusoidal Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Sinusoidal Image", 500, 400)

cv2.imshow("Sinusoidal Image", sinusoid)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()
