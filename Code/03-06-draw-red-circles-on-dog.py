# 03-06 · Assessment task: draw empty RED circles where the RIGHT mouse button is clicked
# Run from the repo root:  python Code/03-06-draw-red-circles-on-dog.py   (ESC to quit)
import cv2

img = cv2.imread('DATA/dog_backpack.jpg')   # BGR, which is what cv2.imshow expects
if img is None:
    raise FileNotFoundError("Image not found: run this script from the repo root")


def draw_circle(event, x, y, flags, param):
    if event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img, (x, y), 10, (0, 0, 255), 2)   # BGR red, thickness 2 = empty circle


cv2.namedWindow(winname='Dog')
cv2.setMouseCallback('Dog', draw_circle)

while True:
    cv2.imshow('Dog', img)
    if cv2.waitKey(1) & 0xFF == 27:   # ESC
        break

cv2.destroyAllWindows()
