"""Generate the neutral sample images used by demo.tex (run: python tools/make_samples.py)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # headless: no display needed
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "img"
INK, FAINT, PAPER = "#333333", "#D9D9D9", "#EFEFEF"
rng = np.random.default_rng(0)  # fixed seed: images are reproducible


def series(path, show_trend=False):
    """Synthetic monthly series (trend + seasonality + noise) styled like the theme."""
    noise = np.random.default_rng(1).normal(0, 0.6, 120)  # own seed: both overlay steps share the noise
    t = np.arange(120)
    trend = 0.08 * t + 10
    y = trend + 2.5 * np.sin(2 * np.pi * t / 12) + noise
    fig, ax = plt.subplots(figsize=(12, 4.6), dpi=150)
    ax.plot(t, y, color=INK, lw=1.6)
    if show_trend:
        ax.plot(t, trend, color="#E06666", lw=3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(FAINT)
    ax.tick_params(colors="#999999")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def tile(path, c1, c2, w=600, h=900):
    """Soft diagonal gradient with blurred blobs: stands in for a photo inside \\card."""
    x, y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    a, b = (np.array(matplotlib.colors.to_rgb(c)) for c in (c1, c2))
    s = ((x + y) / 2)[..., None]
    img = (1 - s) * a + s * b
    for _ in range(5):  # light blobs give the gradient some texture
        cx, cy, r = rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.1, 0.3)
        img += 0.25 * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / r**2)[..., None]
    plt.imsave(path, np.clip(img, 0, 1))


def logo(path):
    """Placeholder logo: a ring plus a wordmark."""
    fig = plt.figure(figsize=(3.2, 1), dpi=300)
    fig.patch.set_alpha(0)
    fig.text(0.18, 0.5, "◯", fontsize=40, color="#3D85C6", va="center", ha="center")
    fig.text(0.36, 0.5, "your logo", fontsize=22, color=INK, va="center", weight="bold")
    fig.savefig(path, transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    series(OUT / "series.png")
    series(OUT / "series-trend.png", show_trend=True)  # overlay step 2
    tile(OUT / "tile-lilac.png", "#D9D2E9", "#8E7CC3")
    tile(OUT / "tile-azure.png", "#9FC5E8", "#3D85C6")
    tile(OUT / "tile-rose.png", "#F4CCCC", "#E06666")
    # landscape covers for \partframe (portrait ones overflow its column)
    tile(OUT / "cover-azure.png", "#9FC5E8", "#D9D2E9", w=1200, h=700)
    tile(OUT / "cover-lilac.png", "#D9D2E9", "#8E7CC3", w=1200, h=700)
    tile(OUT / "cover-rose.png", "#F4CCCC", "#F6B26B", w=1200, h=700)
    logo(OUT / "logo.png")
