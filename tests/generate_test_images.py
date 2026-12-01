"""Generate the 9 synthetic test images used to check the NeuroStroke AI pipeline.

Six brain "phantoms" with a planted lesion, one with no lesion, and two invalid inputs.
These are synthetic shapes for testing pipeline behaviour, NOT medical images.
Usage: python3 generate_test_images.py   (needs numpy and pillow)
"""
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).parent / "images"
rng = np.random.default_rng(7)  # fixed seed so results are reproducible


def phantom(n=512, lesion=None, noise=6, contrast=1.0):
    """Skull ring + brain ellipse; lesion = (x, y, radius, intensity) as fractions of n."""
    y, x = np.mgrid[0:n, 0:n]
    r = np.sqrt(((x - n / 2) / (0.40 * n)) ** 2 + ((y - n / 2) / (0.46 * n)) ** 2)
    img = np.zeros((n, n))
    img[r < 1.0] = 235                                    # skull
    img[r < 0.92] = 110 * contrast + (1 - contrast) * 120  # brain tissue
    if lesion:
        lx, ly, lr, val = lesion
        mask = ((x - lx * n) ** 2 + (y - ly * n) ** 2) < (lr * n) ** 2
        img[mask & (r < 0.92)] = val
    img = img + rng.normal(0, noise, img.shape)
    return np.clip(img, 0, 255).astype(np.uint8)


CASES = {
    "01_dark_lesion": phantom(lesion=(0.62, 0.45, 0.08, 60)),        # ischemic-like
    "02_bright_lesion": phantom(lesion=(0.40, 0.55, 0.06, 190)),     # hemorrhagic-like
    "03_no_lesion": phantom(),
    "04_small_lesion": phantom(lesion=(0.55, 0.60, 0.03, 60)),
    "05_low_contrast_noisy": phantom(lesion=(0.60, 0.40, 0.07, 90), noise=18, contrast=0.9),
    "06_large_2048": phantom(n=2048, lesion=(0.62, 0.45, 0.08, 60)),
    "07_tiny_64": phantom(n=64, lesion=(0.62, 0.45, 0.1, 60), noise=3),
    "08_blank_black": np.zeros((512, 512), np.uint8),
    "09_random_noise": rng.integers(0, 255, (512, 512)).astype(np.uint8),
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, arr in CASES.items():
        Image.fromarray(arr).save(OUT / f"{name}.png")
    print(f"Wrote {len(CASES)} images to {OUT}")
