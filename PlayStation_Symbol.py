import cv2
import numpy as np

img = np.zeros((512, 512, 3), np.uint8)

# Center reference
cx, cy = 256, 256
symbol_y = cy

# Spacing between symbols
spacing = 110

# Symbol X positions in correct order: Triangle, Circle, X, Square
tri_x    = cx - int(spacing * 1.5)   # leftmost
circle_x = cx - int(spacing * 0.5)
cross_x  = cx + int(spacing * 0.5)
sq_x     = cx + int(spacing * 1.5)   # rightmost

# ---------------- TRIANGLE (Green) ----------------
tri_half_width = 32
tri_height = 56
triangle = np.array([
    [tri_x, symbol_y - tri_height // 2],                   # top vertex
    [tri_x - tri_half_width, symbol_y + tri_height // 2],  # bottom-left
    [tri_x + tri_half_width, symbol_y + tri_height // 2]   # bottom-right
], np.int32)
cv2.polylines(img, [triangle], True, (0, 255, 0), 3)       # Green

# ---------------- CIRCLE (Red) ----------------
cv2.circle(img, (circle_x, symbol_y), 30, (0, 0, 255), 3) # Red

# ---------------- X / CROSS (Blue) ----------------
cross_size = 28
cv2.line(img, (cross_x - cross_size, symbol_y - cross_size),
              (cross_x + cross_size, symbol_y + cross_size), (255, 0, 0), 3)  # Blue
cv2.line(img, (cross_x + cross_size, symbol_y - cross_size),
              (cross_x - cross_size, symbol_y + cross_size), (255, 0, 0), 3)  # Blue

# ---------------- SQUARE (Pink) ----------------
sq_size = 28
cv2.rectangle(img,
              (sq_x - sq_size, symbol_y - sq_size),
              (sq_x + sq_size, symbol_y + sq_size),
              (255, 0, 255), 3)                            # Pink

# ---------------- TEXT (Centered) ----------------
text = "PlayStation Symbols"
font = cv2.FONT_HERSHEY_DUPLEX
font_scale = 0.8
thickness = 1

# Get text size to calculate centered X position
(text_width, text_height), _ = cv2.getTextSize(text, font, font_scale, thickness)
text_x = (img.shape[1] - text_width) // 2  # horizontally centered
text_y = 430

cv2.putText(img, text, (text_x, text_y), font, font_scale, (255, 255, 255), thickness)

cv2.imshow("PlayStation Symbols", img)
cv2.waitKey(0)
cv2.destroyAllWindows()