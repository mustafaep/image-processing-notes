---
tags: [concept, opencv, blending]
week: 2
section: "04 - Image Processing"
---

# Blending Images

## Definition (in my own words)
Blending mixes two images pixel by pixel, so both are visible at the same time, like two transparent slides on top of each other. The weights decide which image is stronger.

## The formula
```
new_pixel = alpha * pixel_1 + beta * pixel_2 + gamma
```
```python
blended = cv2.addWeighted(src1=img1, alpha=0.7, src2=img2, beta=0.2, gamma=10)
```
| Parameter | Meaning |
|---|---|
| `alpha` | weight of the first image |
| `beta` | weight of the second image |
| `gamma` | a constant added to every pixel (brightness shift) |

The result is **clipped** to 0–255 (saturation arithmetic), so it never wraps around like plain `uint8` NumPy math would (`250 + 10` → `255`, not `4`).

## Comparing weights
![addWeighted with different weights](../Images/04-addweighted-alpha-beta.png)

- `alpha + beta = 1` (e.g. 0.5 / 0.5) → overall brightness stays the same: a classic **cross-fade**.
- `alpha + beta < 1` (0.3 / 0.3) → the result gets **darker**; `gamma` can bring some brightness back (my 0.7 / 0.2 / +10).
- A big `alpha` with a small `beta` (0.9 / 0.1) → a faint **watermark** on top of the photo.

## The size rule
`addWeighted` only works when both images have the **same size, number of channels and dtype**. Otherwise it raises an error. Options:
1. Resize both to one size (what the lecture did first: 1200×1200, which also **stretches** them, since the aspect ratio changes).
2. Blend only a **region of interest** of the big image that has the small image's size: see [[Pasting and Masking]].

## Used in
- Code: `Code/04-02-blending-and-pasting-images.ipynb`
- [[Week 02 - Filtering and Denoising]]

## Related
- [[Pasting and Masking]]
- [[Resizing and Flipping]]
