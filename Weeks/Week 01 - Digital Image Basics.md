---
week: 1
start: 2026-11-30
status: done
source: "Udemy – Portilla: Course Overview, NumPy and Image Basics, Image Basics with OpenCV"
tags: [image-processing, week-01]
---

# Week 01 - Digital Image Basics

## 🎯 Goal
Pixels, color spaces (RGB/HSV/Lab), channels, images as NumPy arrays.

**Output:** A notebook that loads an image, splits it into channels and converts color spaces.

## 📚 Source
Udemy – *Python for Computer Vision with OpenCV and Deep Learning* (Jose Portilla)

| Section | Status |
|---|---|
| 1 · Course Overview | ✅ done |
| 2 · NumPy and Image Basics | ✅ done |
| 3 · Image Basics with OpenCV | ✅ done (incl. assessment) |

## 📝 Notes
### Section 2 · NumPy and Image Basics
- An image is just a NumPy array of shape `(height, width, channels)` with dtype `uint8` (0–255).
- Shape is always **rows first**: `(H, W)` → pixels are accessed as `img[y, x]`.
- A slice is a **view**: changing it changes the original. Use `.copy()` before editing.
- `np.asarray(PIL_image)` gives a **read-only** array → another reason to `.copy()`.
- A single channel is 2D, so `plt.imshow` applies a colormap; default is viridis, use `cmap='gray'` for real intensity.

### Section 3 · Image Basics with OpenCV
- `cv2.imread` → **BGR** `uint8` array, already NumPy. A wrong path returns `None` **without an error**.
- `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)` before `plt.imshow`; convert back to BGR before `cv2.imwrite` (my `totaly_new.jpg` came out blue because I saved an RGB array).
- `cv2.resize(img, (width, height))`, but `img.shape` is `(height, width, ...)`. Use `fx`/`fy` to keep the aspect ratio.
- `cv2.flip`: `0` vertical, `1` horizontal, `-1` both.
- Drawing: points are `(x, y)`; negative thickness = filled; thickness is centered on the border.
- `cv2.imshow` needs a loop with `cv2.waitKey` + `cv2.destroyAllWindows()`; run window code as a `.py` script, not in Jupyter.
- Mouse callbacks: `namedWindow` → `setMouseCallback(window, func)`; `func(event, x, y, flags, param)` is called by OpenCV on each event.
- Dragging needs state (`drawing`, `ix, iy`) kept with `global`, because the callback reassigns them.
- Drawing on every `MOUSEMOVE` without clearing leaves a trail → redraw from a clean `canvas` copy for a live preview.
- Assessment: RGB array for matplotlib, BGR array for the OpenCV window, and the color tuples follow the array (`(255,0,0)` = red on RGB, blue on BGR). `cv2.fillPoly` fills a polygon.

## 🔑 Concepts
- [[NumPy Arrays]]
- [[Image as a NumPy Array]]
- [[RGB Color Channels]]
- [[Colormaps]]
- [[OpenCV BGR vs RGB]]
- [[Resizing and Flipping]]
- [[Drawing Shapes and Text]]
- [[Mouse Callbacks and Event Loops]]

## 💻 Code / Output
**Section 2**
- `Code/02-01-numpy-arrays.ipynb`: array creation, random numbers, max/argmax, reshape, slicing, view vs copy
- `Code/02-02-images-as-numpy-arrays.ipynb`: open the puppy image, inspect the shape, show each channel, isolate red
- `Code/02-03-numpy-and-image-assessment.ipynb`: section assessment, isolate the blue channel ✅

**Section 3**
- `Code/03-01-opening-images-with-opencv.ipynb`: imread, BGR→RGB, grayscale, resize, flip, imwrite
- `Code/03-02-showing-images-in-a-window.ipynb` + `Code/03-02-show-image-window.py`: `cv2.imshow` window loop
- `Code/03-03-drawing-shapes-and-text.ipynb`: rectangle, circle, line, putText, polylines
- `Code/03-04-mouse-callback-draw-circles.ipynb`: left/right click draws circles
- `Code/03-05-mouse-draw-rectangle.ipynb`: drag to draw rectangles + my live-preview improvement
- `Code/03-06-image-basics-assessment.ipynb` + `Code/03-06-draw-red-circles-on-dog.py`: Section 3 assessment ✅

![BGR vs RGB](../Images/03-bgr-vs-rgb.png)

## ❓ Questions
- Why is `np.asarray(pic)` read-only but `np.array(pic)` writable? → `asarray` avoids copying when it can and shares memory with the PIL image; `np.array` always makes a new, writable array.
- Why did `np.int8` make my drawing window look gray? → `cv2.imshow` scales by dtype: `uint8` is 0–255, float is 0–1. `int8` only holds -128..127, so 255 overflows. Stick to `uint8` (or float in 0–1).
- Why do I need `global` in the rectangle callback? → the callback reassigns `drawing`, `ix`, `iy`; without `global` they would be new local variables and the drag state would be lost between events.
- 

## ✅ Summary of the week
- Sections 1–2 done (Nov 28, ahead of schedule).
- Section 3 done (Dec 5), including the assessment.
- Color spaces (HSV/HLS) from the goal come in Section 4, so they move to Week 02.
- Next: Week 02, Section 4 · Image Processing (color mappings, blending, thresholding, blurring, morphology).
