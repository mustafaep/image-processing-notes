---
tags: [concept, opencv, numpy, masks]
week: 2
section: "04 - Image Processing"
---

# Pasting and Masking

## Definition (in my own words)
- **Pasting:** replace a rectangle of the big image with the small image. Pure NumPy slicing; nothing is mixed.
- **Masking:** paste only **some** pixels of the small image (e.g. the red stamp, not its white background). A **mask** is a single-channel image that says, for every pixel, "use it" (non-zero) or "ignore it" (0).

## 1. Pasting with NumPy slicing
```python
x_offset, y_offset = 0, 0                    # top-left corner of the paste (x = column, y = row)
x_end = x_offset + small_img.shape[1]        # + width
y_end = y_offset + small_img.shape[0]        # + height
large_img[y_offset:y_end, x_offset:x_end] = small_img   # rows (y) first, then columns (x)
```
- The slice and the small image must have the **same shape**.
- `large_img = img1` is **not a copy**: pasting also changes `img1`. Use `img1.copy()` to keep the original (see [[NumPy Arrays]]: view vs copy).
- Result: the whole rectangle is covered, including the stamp's white background.

## 2. Region of interest (ROI)
The part of the big image the small one will land on, cut to exactly the small image's size:
```python
y_offset = img1.shape[0] - img2.shape[0]     # bottom-right corner
x_offset = img1.shape[1] - img2.shape[1]
roi = img1[y_offset:, x_offset:]
```
A slice beyond the edge (my `943` instead of `934`) does not raise an error: NumPy just stops at the edge. That hides typos, so it is safer to use `img.shape`.

## 3. Building the mask
```python
img2gray = cv2.cvtColor(img2, cv2.COLOR_RGB2GRAY)   # 1 channel
mask_inv = cv2.bitwise_not(img2gray)                # v -> 255 - v
```
White background (255) → **0**, the darker stamp → **bright**. So `mask_inv` is "on" only where the stamp is. The mask is not purely black and white (values up to ~195), but OpenCV treats **any non-zero** mask value as "on".

## 4. Bitwise operations with a mask
| Operation | Per pixel |
|---|---|
| `cv2.bitwise_not(a)` | flips the bits: `255 - a` for uint8 |
| `cv2.bitwise_and(a, b)` | 1 only where both bits are 1 → keeps what both share |
| `cv2.bitwise_or(a, b)` | 1 where either bit is 1 → never darker than either input |
| `..., mask=m` | the operation is done only where `m != 0`; elsewhere the output is **0 (black)** |

`cv2.bitwise_or(img2, img2, mask=mask_inv)`: `x OR x = x`, so this simply **copies `img2` where the mask is on** and makes everything else black. That's a common trick to "cut out" the masked part.

## 5. The full pipeline (end of the lecture)
```python
white_bg = np.full(img2.shape, 255, dtype=np.uint8)        # a pure white image (np.full: every element = 255)
bk = cv2.bitwise_or(white_bg, white_bg, mask=mask_inv)     # white stamp shape on black
fg = cv2.bitwise_or(img2, img2, mask=mask_inv)             # red stamp on black
final_roi = cv2.bitwise_or(roi, fg)                        # stamp on top of the backpack
large_img = img1.copy()
large_img[y_offset:y_offset + rows, x_offset:x_offset + cols] = final_roi
```
![Mask pipeline](../Images/04-mask-pasting-steps.png)

> `bk` is built in the lecture but not used in the final result; it shows the stamp's shape in white, which makes it easy to check the mask.
> In my notebook `large_img = img1` (no copy), so `img1` is changed too; `img1.copy()` keeps the original.

## Three methods side by side
![Paste vs blend vs mask](../Images/04-paste-vs-blend-vs-mask.png)

| Method | What you get | When |
|---|---|---|
| Paste (slicing) | full rectangle, background included | a logo with no background, a thumbnail |
| `addWeighted` on the ROI | everything semi-transparent, white box included | fades, soft overlays |
| Mask + bitwise | only the shape is pasted | watermarks, stickers, logos with a background to remove |

### ⚠️ A detail of `bitwise_or`
OR can only turn bits **on**, so the result is never darker than the ROI. On the dark backpack the red stamp looks a bit lighter and pinkish: the backpack's pixel bits are mixed into it. A "clean" paste would first black out the stamp area in the ROI (`cv2.bitwise_and(roi, roi, mask=cv2.bitwise_not(mask))`) and then add `fg`. This method is still exactly what the lecture shows, and it works well on light backgrounds.

## Used in
- Code: `Code/04-02-blending-and-pasting-images.ipynb`
- [[Week 02 - Filtering and Denoising]]

## Related
- [[Blending Images]]
- [[NumPy Arrays]]
- [[Image as a NumPy Array]]
