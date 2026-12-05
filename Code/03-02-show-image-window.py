# 03-02 · Show an image in an OpenCV window (run as a script, not in Jupyter)
# Run from the repo root:  python Code/03-02-show-image-window.py
import cv2

# The path is relative to where the script is RUN from (the repo root), not where the file is.
# That's why it is 'DATA/...' here but '../DATA/...' in the notebooks (they run from Code/).
img = cv2.imread('DATA/00-puppy.jpg')
if img is None:
    raise FileNotFoundError("Image not found: run this script from the repo root")

# the image is too big for my screen, so I resize it to half of its original size
img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

while True:
    cv2.imshow('Puppy', img)

    # wait at least 1 ms for a key, AND stop if that key is ESC (27)
    # & 0xFF keeps only the last 8 bits of the key code (needed on some systems)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cv2.destroyAllWindows()
