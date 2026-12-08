import cv2
import numpy as np

image_path = r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png"

# Read original image
original_image = cv2.imread(image_path)

if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

# Convert image to grayscale
image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

# Log Transformation Formula: s = c * log(1 + r)

image_float = image.astype(np.float32)
c_log = 255 / np.log(1 + np.max(image_float))

log_transformed = c_log * np.log(1 + image_float)
log_transformed = np.clip(log_transformed, 0, 255).astype(np.uint8)

# Power-Law (Gamma) Transformation Formula
gamma = 0.5
c_gamma = 255 / (255 ** gamma)

power_law_transformed = c_gamma * (image.astype(np.float32) ** gamma)
power_law_transformed = np.clip(power_law_transformed, 0, 255).astype(np.uint8)

# Set image window size
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Log Transformed Image", cv2.WINDOW_NORMAL)
cv2.namedWindow(f"Power-Law (Gamma={gamma}) Image", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Image", 400, 300)
cv2.resizeWindow("Log Transformed Image", 400, 300)
cv2.resizeWindow(f"Power-Law (Gamma={gamma}) Image", 400, 300)

# Display images
cv2.imshow("Original Image", original_image)
cv2.imshow("Log Transformed Image", log_transformed)
cv2.imshow(f"Power-Law (Gamma={gamma}) Image", power_law_transformed)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()

# Save transformed images
cv2.imwrite('log_transformed.png', log_transformed)
cv2.imwrite(f'powerlaw_gamma_{gamma}.png', power_law_transformed)

print("Log transformed image saved as 'log_transformed.png'")
print(f"Power-law (gamma={gamma}) image saved as 'powerlaw_gamma_{gamma}.png'")
