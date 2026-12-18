---
tags: [concept, color, opencv]
week: 2
section: "04 - Image Processing"
---

# Color Spaces - HSV and HLS

## Definition (in my own words)
A color space is a way to describe a color with numbers. RGB describes **how much red, green and blue light** is mixed. HSV and HLS (both from the 1970s) describe a color the way people talk about it: **which color, how vivid, how bright**.

| Channel | Question | OpenCV range (uint8) |
|---|---|---|
| **H**ue | What color? (angle on the color wheel: red → yellow → green → cyan → blue → magenta → red) | 0–179 (degrees ÷ 2, so 360° fits in one byte) |
| **S**aturation | How vivid? 0 = gray, max = pure color | 0–255 |
| **V**alue (HSV) | How bright? = the brightest of R, G, B | 0–255 |
| **L**ightness (HLS) | How light or dark? = (brightest + darkest) / 2 | 0–255 |

## HSV vs HLS
- **HSV cylinder:** V = max → the top is all the pure, bright colors (V is max for both white and pure red).
- **HLS cylinder:** L = max is always **pure white**, L = 0 is black, and pure colors sit in the middle (L = 0.5). That's why "absolute lightness is just pure white".
- OpenCV writes it **HLS** (channel order H, L, S), not HSL.

## In code
```python
img = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)   # from BGR directly: cv2.COLOR_BGR2HSV
hls = cv2.cvtColor(img, cv2.COLOR_RGB2HLS)
```

## ⚠️ Don't judge HSV by `plt.imshow`
`plt.imshow(hsv)` shows H, S, V **as if they were R, G, B**, so the colors look strange. It is not wrong; it just isn't an image to look at. Look at the channels one by one:

![HSV and HLS channels](../Images/04-hsv-hls-channels.png)

What the channels show on the puppy:
- **H:** the dog is almost one hue (orange-red), the background another (green) → the object stands out in a single channel.
- **S:** the ears are the most saturated (strong orange); the white forehead patch has almost no saturation.
- **V / L:** basically a grayscale version of the image: brightness only, no color.

## Why it matters
In RGB, a shadow on the orange ear changes all three numbers. In HSV, mostly V changes and H stays nearly the same. So **selecting an object by its color** is much easier in HSV, e.g. `cv2.inRange(hsv, lower, upper)` for color tracking, skin detection or lane lines later in the course. It also connects to my RL image enhancement project: adjusting brightness in V or L changes lighting without shifting colors.

## Used in
- Code: `Code/04-01-color-mapping.ipynb`
- [[Week 02 - Filtering and Denoising]]

## Related
- [[RGB Color Channels]]
- [[OpenCV BGR vs RGB]]
- [[Colormaps]]
