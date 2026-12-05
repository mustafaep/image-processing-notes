---
tags: [concept, opencv, geometry]
week: 1
section: "03 - Image Basics with OpenCV"
---

# Resizing and Flipping

## Resizing: `cv2.resize`
Two ways to give the new size:

| Way | Code | Result for a (1300, 1950, 3) image | Aspect ratio |
|---|---|---|---|
| exact size | `cv2.resize(img, (1000, 400))` | `(400, 1000, 3)` | ❌ changes (stretched) |
| scale factors | `cv2.resize(img, (0,0), fx=0.5, fy=0.5)` | `(650, 975, 3)` | ✅ kept (if `fx == fy`) |

### ⚠️ The order trap
- `dsize` is **(width, height)**: x first
- `img.shape` is **(height, width, channels)**: rows first

So `(1000, 400)` means 1000 wide and 400 tall, and the shape comes back as `(400, 1000, 3)`.

### Keyword arguments
`cv2.resize(img, (0,0), img, 0.5, 0.5)` also works, but the third positional argument is `dst` (output array), not `fx`. Writing `fx=0.5, fy=0.5` is clearer and avoids this mistake.

## Flipping: `cv2.flip(img, flipCode)`
| `flipCode` | Effect | Same as |
|---|---|---|
| `0` | vertical: upside down (around the x-axis) | `img[::-1, :]` |
| `1` | horizontal: mirror (around the y-axis) | `img[:, ::-1]` |
| `-1` | both | rotate 180° |

![Resize and flip](../Images/03-resize-and-flip.png)

## When it matters later
- Neural networks need a fixed input size (e.g. 224×224) → resize, ideally **keeping the aspect ratio** and padding the rest.
- Horizontal flip is the most common **data augmentation**: a mirrored cat is still a cat. A vertical flip usually is not realistic (e.g. for street scenes).

## Used in
- Code: `Code/03-01-opening-images-with-opencv.ipynb`, `Code/03-02-show-image-window.py`
- [[Week 01 - Digital Image Basics]]

## Related
- [[NumPy Arrays]] (slicing with `::-1`)
- [[OpenCV BGR vs RGB]]
