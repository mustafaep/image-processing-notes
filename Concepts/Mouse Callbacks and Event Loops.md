---
tags: [concept, opencv, gui]
week: 1
section: "03 - Image Basics with OpenCV"
---

# Mouse Callbacks and Event Loops

## Definition (in my own words)
`cv2.imshow` opens a real window outside the notebook. The window only stays alive and reacts while a **loop** keeps calling `cv2.waitKey`. A **callback** is a function I give to OpenCV; OpenCV calls it by itself every time something happens with the mouse inside the window.

## The window loop
```python
while True:
    cv2.imshow('win', img)               # redraw the current image
    if cv2.waitKey(20) & 0xFF == 27:     # wait 20 ms for a key; 27 = ESC
        break
cv2.destroyAllWindows()                  # close the window(s)
```
| Part | Why |
|---|---|
| `cv2.waitKey(ms)` | processes window events and waits for a key; returns the key code, or -1 if none. `waitKey(0)` waits forever |
| `& 0xFF` | keeps the last 8 bits of the key code (needed on some systems) |
| `27` | ESC key code; `ord('q')` would be the q key |
| `destroyAllWindows()` | without it the window can hang, especially in Jupyter |

## Mouse callbacks
```python
def draw_circle(event, x, y, flags, param):   # the signature OpenCV expects
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img, (x, y), 100, (0, 255, 0), -1)

cv2.namedWindow('my_drawing')                     # 1) create the window first
cv2.setMouseCallback('my_drawing', draw_circle)   # 2) attach the function to it
```
- `event`: what happened: `EVENT_LBUTTONDOWN`, `EVENT_RBUTTONDOWN`, `EVENT_MOUSEMOVE`, `EVENT_LBUTTONUP`, ...
- `x, y`: where it happened (pixel coordinates)
- The callback changes the **global** `img`; the loop shows the change on the next `imshow`.

## Clicking vs dragging
- One click → handle `EVENT_LBUTTONDOWN` alone (03-04, circles).
- Dragging a shape (03-05, rectangle) needs **state that survives between calls**: `drawing` (is the button held down?) and `ix, iy` (where did the drag start?).

| Event | What the rectangle code does |
|---|---|
| `EVENT_LBUTTONDOWN` | `drawing = True`, remember the start point `ix, iy = x, y` |
| `EVENT_MOUSEMOVE` | if `drawing`: draw the rectangle from `(ix, iy)` to the current `(x, y)` |
| `EVENT_LBUTTONUP` | `drawing = False`, draw the final rectangle |

### Why `global`?
The callback **reassigns** `drawing`, `ix` and `iy`. In Python, assigning to a name inside a function creates a new **local** variable unless the name is declared `global`. Without it the values would be lost after each call, and the next event would not know a drag had started.
`img` does not need `global` in the course version: `cv2.rectangle(img, ...)` changes the array **in place**, and `img = ...` is never written inside the function. (Reading or mutating a global is fine; only reassigning needs `global`.)

### The "strange shape" when changing direction
Every `MOUSEMOVE` paints a filled rectangle **permanently** into `img`. Moving back or shrinking cannot erase the bigger rectangles drawn a moment earlier, so the result is the union of all intermediate rectangles. Dragging smoothly in one direction hides the problem; changing direction shows it.

**Fix (my improvement in `03-05`):** keep a `canvas` with only the finished rectangles. On each mouse move, `img = canvas.copy()` and draw just the current preview. Draw into `canvas` only on `LBUTTONUP`. Now `img` is reassigned, so it goes into `global` too. This "redraw from a clean base every frame" idea is how most interactive drawing tools work.

## Notebook vs script
| | Jupyter notebook | `.py` script |
|---|---|---|
| `cv2.imshow` windows | can freeze the kernel | reliable |
| Relative paths | from the notebook's folder (`../DATA/`) | from where you **run** it (repo root → `DATA/`) |

That's why the course runs window code as scripts (`Code/03-02-show-image-window.py`).

## Used in
- Code: `Code/03-02-showing-images-in-a-window.ipynb`, `Code/03-02-show-image-window.py`, `Code/03-04-mouse-callback-draw-circles.ipynb`, `Code/03-05-mouse-draw-rectangle.ipynb`, `Code/03-06-draw-red-circles-on-dog.py`
- [[Week 01 - Digital Image Basics]]

## Related
- [[Drawing Shapes and Text]]
