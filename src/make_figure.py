"""Ladder figure: headline exact match after each rule is added (reads outputs/backtest_2027.md)."""
import re
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "outputs" / "backtest_2027.md"
OUT = ROOT / "outputs" / "ladder_2027.png"
BAR = 97  # frozen exact-match bar, percent (docs/preregistration.md)

LABELS = ["Weighted mean of stars", "+ reward factor", "+ CAI",
          "+ with/without runs\nand 4+ rule"]


def read_ladder(path):
    """Return (n, [(count, pct), ...]) for the four ladder rungs, headline exact column."""
    text = Path(path).read_text()
    n = int(re.search(r"Headline exact match: \d+ of (\d+)", text).group(1))
    rungs = []
    for line in text.splitlines():
        if re.match(r"\| [1-4]\. ", line):
            cell = line.split("|")[2]            # "Headline exact" column
            m = re.search(r"(\d+) \((\d+\.\d)%\)", cell)
            rungs.append((int(m.group(1)), float(m.group(2))))
    if len(rungs) != 4:
        raise ValueError(f"expected 4 ladder rows, found {len(rungs)}")
    return n, rungs


def draw(n, rungs, out):
    ink, soft, grid, blue = "#191919", "#666666", "#e6e6e6", "#257de0"
    fig, ax = plt.subplots(figsize=(8, 3.6), dpi=200)
    ys = list(range(len(rungs)))[::-1]                      # first rung on top
    pcts = [p for _, p in rungs]
    ax.barh(ys, pcts, height=0.5, color=blue, zorder=3)
    ax.axvline(BAR, color=ink, linestyle=(0, (4, 3)), linewidth=1, zorder=4)
    ax.text(BAR - 0.8, 3.52, f"frozen bar: {BAR}%", ha="right", va="bottom",
            fontsize=8.5, color=ink)
    for y, (c, p) in zip(ys, rungs):
        ax.text(1.5, y, f"{p:.1f}%  ({c} of {n})", ha="left", va="center",
                fontsize=9.5, color="white", fontweight="bold", zorder=5)
    ax.set_yticks(ys)
    ax.set_yticklabels(LABELS, fontsize=9, color=ink)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, 3.9)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels([f"{t}%" for t in (0, 25, 50, 75, 100)], fontsize=8.5, color=soft)
    ax.xaxis.grid(True, color=grid, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(grid)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", length=0)
    ax.set_title(f"Headline contracts reproduced exactly, by rule added (n = {n})",
                 loc="left", fontsize=10.5, color=ink, pad=10)
    fig.tight_layout()
    fig.savefig(out, facecolor="white")
    plt.close(fig)


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else SRC
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT
    n, rungs = read_ladder(src)
    out.parent.mkdir(exist_ok=True)
    draw(n, rungs, out)
    print("wrote", out)


if __name__ == "__main__":
    main()