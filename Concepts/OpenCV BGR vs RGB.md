---
tags: [concept, opencv, color]
week: 1
section: "03 - Image Basics with OpenCV"
---

# OpenCV BGR vs RGB

## Definition (in my own words)
OpenCV stores the three color channels in **B, G, R** order. matplotlib, PIL and almost everything else use **R, G, B**. The pixel values are the same; only the **meaning of index 0 and index 2** is swapped. If the two sides do not agree, red and blue get swapped on screen.

| Library | Channel order | `img[:,:,0]` is |
|---|---|---|
| OpenCV (`cv2.imread`, `cv2.imshow`, `cv2.imwrite`, drawing colors) | BGR | Blue |
| matplotlib (`plt.imshow`), PIL | RGB | Red |

## The three cases from my code
![BGR vs RGB](../Images/03-bgr-vs-rgb.png)

1. **`plt.imshow(cv2.imread(...))`** → the orange puppy turns blue: matplotlib reads the blue channel as red.
2. **`cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`** → correct colors in matplotlib.
3. **`cv2.imwrite('totaly_new.jpg', fix_img)`** where `fix_img` is RGB → the **saved file** is blue. `imwrite` assumes BGR, so the swap happens again when saving.
   Measured: true mean (R, G, B) = (57, 52, 44); the saved file = (44, 52, 57) → red and blue exactly swapped.

## Rule
```python
img = cv2.imread(path)                       # BGR
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)   # for matplotlib / PIL / most deep-learning models
cv2.imshow('win', img)                       # OpenCV window: keep BGR
cv2.imwrite(path, cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))   # back to BGR before saving
```
Stay in BGR while you are inside OpenCV; convert only at the border (displaying with matplotlib, saving an RGB array, feeding a model).

## The same applies to drawing colors
`color=(0, 0, 255)` is **blue** when the array is shown with `plt.imshow`, but **red** in a `cv2.imshow` window. See [[Drawing Shapes and Text]].

## The assessment trap
In `03-06` I used both sides in one notebook:
- `fix_image` (RGB, for matplotlib): `(255, 0, 0)` → **red** box ✅
- `img` (BGR, for the OpenCV window): the task wanted red circles, but `(255, 0, 0)` would be **blue** there → it has to be `(0, 0, 255)`.

Same tuple, different color, depending on which array and which display.

## Why BGR? (history)
The usual explanation: BGR was a common pixel order among camera makers and image formats (e.g. Windows bitmaps) when OpenCV was first written, and it was never changed so that old code keeps working.

## Used in
- Code: `Code/03-01-opening-images-with-opencv.ipynb`, `Code/03-03-drawing-shapes-and-text.ipynb`
- [[Week 01 - Digital Image Basics]]

## Related
- [[RGB Color Channels]]
- [[Image as a NumPy Array]]
- [[Resizing and Flipping]]
