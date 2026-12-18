---
week: 2
start: 2026-12-07
status: in-progress
source: "Udemy – Portilla: Image Processing (part 1)"
tags: [image-processing, week-02]
---

# Week 02 - Filtering and Denoising

## 🎯 Goal
Color spaces (moved from Week 01), thresholding, blending, blurring, Gaussian/median/bilateral filters, morphology.

**Output:** A notebook comparing 3 filters on the same noisy photo.

## 📚 Source
Udemy – *Python for Computer Vision with OpenCV and Deep Learning* (Jose Portilla), Section 4: Image Processing

| Lecture | Status |
|---|---|
| Color Mappings | ✅ done |
| Blending and Pasting Images | ✅ done |
| Image Thresholding | ⏳ next |
| Blurring and Smoothing | |
| Morphological Operators | |
| Gradients | |
| Histograms | |

## 📝 Notes
### Color Mappings
- HSV (hue, saturation, value) and HLS (hue, lightness, saturation) describe color like people do: which color, how vivid, how bright.
- In OpenCV (uint8): H = 0–179, S and V/L = 0–255. OpenCV writes **HLS**, not HSL.
- `plt.imshow(hsv)` shows H, S, V as if they were R, G, B → look at the channels separately.
- Color lives mostly in H, so selecting an object by color is easier in HSV than in RGB.

### Blending and Pasting
- `cv2.addWeighted(img1, alpha, img2, beta, gamma)` → `alpha*img1 + beta*img2 + gamma`, clipped to 0–255. It needs images of the same size.
- `alpha + beta = 1` keeps the brightness; less than 1 makes the result darker (gamma can compensate).
- Pasting = NumPy slicing: `large[y:y+h, x:x+w] = small`. It covers the whole rectangle.
- Different sizes → work on a **ROI** (region of interest) of the large image.
- **Mask:** a single-channel image, non-zero = use this pixel. `bitwise_not` of the grayscale stamp gives a mask that is on only where the stamp is.
- `np.full(shape, value, dtype)` → an array where every element is `value` (`white_bg`).
- `cv2.bitwise_or(x, x, mask=m)` → copies `x` only where the mask is on, black elsewhere (`bk`, `fg`). Then `bitwise_or(roi, fg)` puts the stamp on the ROI, and slicing pastes the ROI back.

## 🔑 Concepts
- [[Color Spaces - HSV and HLS]]
- [[Blending Images]]
- [[Pasting and Masking]]
- [[Convolution and Kernels]]
- [[Gaussian Filter]]
- [[Morphological Operations]]

## 💻 Code / Output
- `Code/04-01-color-mapping.ipynb`: RGB → HSV / HLS
- `Code/04-02-blending-and-pasting-images.ipynb`: `addWeighted`, pasting with slicing, ROI, mask with `bitwise_not`, cutting out the stamp with `bitwise_or(..., mask=)` and pasting it back

![Paste vs blend vs mask](../Images/04-paste-vs-blend-vs-mask.png)

## ❓ Questions
- Why is hue 0–179 and not 0–360 in OpenCV? → in a `uint8` image a value can be at most 255, so OpenCV stores degrees ÷ 2.
- Why does the stamp look lighter on the backpack after `bitwise_or`? → OR only turns bits on, so the result is never darker than the background. A clean paste blacks out the area first with `bitwise_and`.
- 

## ✅ Summary of the week
- 
