---
tags: [concept, opencv, drawing]
week: 1
section: "03 - Image Basics with OpenCV"
---

# Drawing Shapes and Text

## Definition (in my own words)
OpenCV's drawing functions paint directly into the image array (**in place**: they change the array you pass and also return it). They are used to show results: bounding boxes, detected points, labels, etc.

## The functions
| Function | Key arguments |
|---|---|
| `cv2.rectangle(img, pt1, pt2, color, thickness)` | `pt1` = top-left, `pt2` = bottom-right |
| `cv2.circle(img, center, radius, color, thickness)` | `center=(x, y)` |
| `cv2.line(img, pt1, pt2, color, thickness)` | start and end points |
| `cv2.putText(img, text, org, fontFace, fontScale, color, thickness, lineType)` | `org` = bottom-left of the text |
| `cv2.polylines(img, [pts], isClosed, color, thickness)` | `pts` shape `(N, 1, 2)`, `int32` |
| `cv2.fillPoly(img, [pts], color)` | filled polygon; no thickness argument (found for the assessment bonus) |

## Things I learned from my code
- **Points are `(x, y)`** = (column, row). Array indexing is the opposite: `img[y, x]`.
- **Negative thickness = filled.** `-1`, `-8`, ... all fill; `cv2.FILLED` (= -1) is the clearest way to write it.
- **Thickness is centered on the border.** With `thickness=10`, 5 px go inside and 5 px outside (checked: a rectangle from x=20 to 40 is drawn from x=15 to 45). At the image edge the outer half is cut off.
- **dtype:** the course uses `np.int16`, but in my run `putText` needed `uint8`, the standard image type. Converting with `.astype(np.uint8)` solved it.
- **Polygons** need the points reshaped to `(N, 1, 2)`: `vertices.reshape((-1, 1, 2))`, where `-1` lets NumPy calculate N.
- `cv2.LINE_AA` = anti-aliased, smooth edges for text and curves.

## Finding the right coordinates (assessment)
Drawing a box around the dog's face took two tries. The first box, `(200, 390)` to `(600, 780)`, was too low: it cut the top of the ears. The final one, `(190, 360)` to `(610, 740)`, fits.
Tip: show the image with `plt.imshow` and read **x from the horizontal axis, y from the vertical axis**, then adjust.

![Face box coordinates](../Images/03-06-face-box-coordinates.png)

## Same array, two displays
![Drawing shapes](../Images/03-drawing-shapes.png)

The color tuples are interpreted differently: matplotlib reads them as RGB, OpenCV as BGR. The square drawn with `(0, 0, 255)` is blue in my notebook but would be red in a `cv2.imshow` window. See [[OpenCV BGR vs RGB]].

## Used in
- Code: `Code/03-03-drawing-shapes-and-text.ipynb`, `Code/03-04-mouse-callback-draw-circles.ipynb`, `Code/03-06-image-basics-assessment.ipynb`
- [[Week 01 - Digital Image Basics]]

## Related
- [[Mouse Callbacks and Event Loops]]
- [[OpenCV BGR vs RGB]]
- [[NumPy Arrays]]
