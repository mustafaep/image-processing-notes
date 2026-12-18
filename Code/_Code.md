# Code

Jupyter notebooks and scripts, named `<section>-<lesson>-<topic>` so they sort in course order.
Notebooks read images from `../DATA/` (course data, not in the repo). `output/` holds files the code writes; it is not pushed.

## Section 2 · NumPy and Image Basics
| File | Topic |
|---|---|
| `02-01-numpy-arrays.ipynb` | NumPy basics: creation, random, max/argmax, reshape, slicing, view vs copy |
| `02-02-images-as-numpy-arrays.ipynb` | PIL → NumPy, image shape, color channels, isolating red |
| `02-03-numpy-and-image-assessment.ipynb` | Section 2 assessment: isolate the blue channel |

## Section 3 · Image Basics with OpenCV
| File | Topic |
|---|---|
| `03-01-opening-images-with-opencv.ipynb` | `cv2.imread`, BGR → RGB, grayscale, resize, flip, `cv2.imwrite` |
| `03-02-showing-images-in-a-window.ipynb` | `cv2.imshow` from a notebook |
| `03-02-show-image-window.py` | the same as a script (run from the repo root) |
| `03-03-drawing-shapes-and-text.ipynb` | rectangle, circle, line, text, polygon |
| `03-04-mouse-callback-draw-circles.ipynb` | mouse callback: click to draw circles |
| `03-05-mouse-draw-rectangle.ipynb` | mouse callback: drag to draw rectangles + live-preview improvement |
| `03-06-image-basics-assessment.ipynb` | Section 3 assessment: BGR→RGB, flip, face box, triangle, `fillPoly` |
| `03-06-draw-red-circles-on-dog.py` | assessment script: right click draws empty red circles (run from the repo root) |

## Section 4 · Image Processing
| File | Topic |
|---|---|
| `04-01-color-mapping.ipynb` | RGB → HSV / HLS color spaces |
| `04-02-blending-and-pasting-images.ipynb` | `addWeighted` blending, pasting with slicing, ROI, mask, `bitwise_or` with a mask, watermark pasted back |
