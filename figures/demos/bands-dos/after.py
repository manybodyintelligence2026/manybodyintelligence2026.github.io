"""AFTER demo (Option 1): orbital-character fat bands + orbital PDOS.

Same model as before.py, built with `/figure-style` + `/render-and-look`:
- APS double-column canvas (178 x 84 mm), mbi.mplstyle fonts.
- Every band is coloured by its orbital character with the diverging Crameri `vik` (p brown, d blue),
  the two inverted bands drawn thick. The PDOS is computed from the same weights, so the colours of the
  bands and of the PDOS agree (the remote bands carry most of the PDOS, so they must be coloured too).
- The same two words, "p" and "d", label the colour bar and the PDOS.
- The SOC gap and E_F carried across both panels; a small Brillouin-zone inset shows the path.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize

from before import synthesize_inverted_bands_and_dos

HERE = Path(__file__).resolve().parent
STYLE = HERE.parents[1] / "skills" / "figure-style" / "mbi.mplstyle"
SCM_ROOT = Path(os.environ.get("SUPERSOLIDPHONONS_SCM_ROOT", r"D:\[Colormaps]"))
MM = 1.0 / 25.4
LBL = dict(fontsize=8.6, fontweight="bold", va="bottom", ha="left")
# d-orbital weight of the six remote bands, as in before.py (they set most of the PDOS)
BG_WD = (0.12, 0.18, 0.22, 0.28, 0.85, 0.90)


def load_crameri(name: str) -> LinearSegmentedColormap:
    f = SCM_ROOT / name / f"{name}.txt"
    if f.exists():
        arr = np.loadtxt(f)
        return LinearSegmentedColormap.from_list(name, arr, N=len(arr))
    return plt.get_cmap("coolwarm")


def coloured_line(ax, x, y, wd, cmap, lw, alpha=1.0, z=4):
    pts = np.column_stack([x, y]).reshape(-1, 1, 2)
    segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
    lc = LineCollection(segs, cmap=cmap, norm=Normalize(0, 1), linewidths=lw, capstyle="round",
                        joinstyle="round", alpha=alpha, zorder=z)
    lc.set_array(0.5 * (wd[:-1] + wd[1:]))
    ax.add_collection(lc)


def main() -> None:
    plt.style.use(STYLE)
    vik = load_crameri("vik")
    # d weight 0 -> p (brown end of vik), 1 -> d (blue end); keep away from the near-white centre
    cmap = LinearSegmentedColormap.from_list("pd", vik(np.linspace(0.90, 0.10, 256)))
    c_p, c_d = cmap(0.0), cmap(1.0)

    s, ev, ec, pv, pc, bg, E_grid, dos_d, dos_p = synthesize_inverted_bands_and_dos()
    wd_v, wd_c = 0.5 * (1 + pv), 0.5 * (1 + pc)

    W, H = 178 * MM, 84 * MM
    b, h = 0.145, 0.70
    fig = plt.figure(figsize=(W, H))
    ax1 = fig.add_axes([0.075, b, 0.555, h])
    ax2 = fig.add_axes([0.655, b, 0.255, h], sharey=ax1)
    cax = fig.add_axes([0.925, b + 0.18, 0.012, h - 0.36])

    allb = np.vstack([ev, ec, *bg])
    ylim = (float(allb.min()) - 0.3, float(allb.max()) + 0.3)   # from the data, so no band is cut off
    gap_lo, gap_hi = float(ev.max()), float(ec.min())
    for ax in (ax1, ax2):
        ax.axhspan(gap_lo, gap_hi, color="#F1EDE6", lw=0, zorder=0)
        ax.axhline(0.0, color="#6A645C", lw=0.55, ls=(0, (4, 2.5)), zorder=1)
    for xt in (1.0, 2.0):
        ax1.axvline(xt, color="#E2DCD3", lw=0.5, zorder=0)

    for band, wd in zip(bg, BG_WD):
        coloured_line(ax1, s, band, np.full_like(s, wd), cmap, lw=0.9, alpha=0.55, z=2)
    for band, wd in ((ev, wd_v), (ec, wd_c)):
        coloured_line(ax1, s, band, wd, cmap, lw=1.1 + 1.9 * np.abs(2 * wd[:-1] - 1), z=4)

    ax1.annotate("band inversion", xy=(0.03, 0.60), xytext=(0.22, 1.25), fontsize=7.0, ha="left", va="center",
                 arrowprops=dict(arrowstyle="-", color="#4A453F", lw=0.6, shrinkA=1, shrinkB=1), zorder=6)
    xg = 0.36
    ax1.annotate("", xy=(xg, gap_hi), xytext=(xg, gap_lo),
                 arrowprops=dict(arrowstyle="<->", color="#4A453F", lw=0.7, shrinkA=0, shrinkB=0), zorder=6)
    # label on E_F with a halo in the gap colour, so the dashed line breaks cleanly around it
    ax1.text(xg + 0.06, 0.0, r"$\Delta_{\mathrm{SOC}}$", fontsize=7.6, va="center", ha="left", zorder=7,
             bbox=dict(facecolor="#F1EDE6", edgecolor="none", pad=1.5))
    ax1.text(2.97, 0.06, r"$E_F$", fontsize=7.0, color="#6A645C", ha="right", va="bottom")

    # Brillouin-zone inset (path Gamma-X-M-Gamma)
    ax_bz = ax1.inset_axes([0.018, 0.03, 0.15, 0.22])
    ax_bz.set_xlim(-1.45, 1.45); ax_bz.set_ylim(-1.45, 1.45); ax_bz.set_aspect("equal")
    ax_bz.add_patch(patches.Rectangle((-1, -1), 2, 2, fc="#FAF8F4", ec="#6E6A63", lw=0.6))
    ax_bz.plot([0, 1, 1, 0], [0, 0, 1, 0], color="#1D5E57", lw=1.0)
    ax_bz.scatter([0, 1, 1], [0, 0, 1], s=6, color="#1D5E57", zorder=5)
    ax_bz.text(-0.12, -0.12, r"$\Gamma$", fontsize=6.6, ha="right", va="top")
    ax_bz.text(1.08, -0.05, r"$\mathrm{X}$", fontsize=6.4, ha="left", va="center")
    ax_bz.text(1.08, 1.0, r"$\mathrm{M}$", fontsize=6.4, ha="left", va="center")
    ax_bz.axis("off")

    ax1.set_xlim(0.0, 3.0); ax1.set_ylim(*ylim)
    ax1.set_xticks([0.0, 1.0, 2.0, 3.0], [r"$\Gamma$", r"$\mathrm{X}$", r"$\mathrm{M}$", r"$\Gamma$"])
    ax1.set_ylabel(r"$E - E_F$ (eV)")
    ax1.text(0.0, 1.035, "a   Band structure, coloured by orbital character", transform=ax1.transAxes, **LBL)

    # b: PDOS from the same weights, p to the left and d to the right
    ax2.axvline(0.0, color="#1E1D1B", lw=0.55, zorder=3)
    ax2.fill_betweenx(E_grid, -dos_p, 0, color=c_p, alpha=0.30, lw=0, zorder=2)
    ax2.plot(-dos_p, E_grid, color=c_p, lw=1.0, zorder=3)
    ax2.fill_betweenx(E_grid, 0, dos_d, color=c_d, alpha=0.28, lw=0, zorder=2)
    ax2.plot(dos_d, E_grid, color=c_d, lw=1.0, zorder=3)
    dmax = max(float(dos_p.max()), float(dos_d.max())) * 1.12
    ax2.set_xlim(-dmax, dmax)
    ax2.set_xticks([-2, -1, 0, 1, 2], ["2", "1", "0", "1", "2"])
    ax2.tick_params(axis="y", labelleft=False)
    ax2.set_xlabel("PDOS (states/eV)")
    ax2.text(-dmax * 0.9, 2.95, r"$p$", color=c_p, fontsize=9, ha="left", va="center")
    ax2.text(dmax * 0.9, 2.95, r"$d$", color=c_d, fontsize=9, ha="right", va="center")
    ax2.text(0.0, 1.035, "b   Projected density of states", transform=ax2.transAxes, **LBL)

    cb = fig.colorbar(plt.cm.ScalarMappable(cmap=cmap, norm=Normalize(0, 1)), cax=cax)
    cb.set_ticks([0, 0.5, 1]); cb.set_ticklabels([r"$p$", "mixed", r"$d$"])
    cb.ax.tick_params(labelsize=7.0, length=2.0, width=0.5, pad=2)
    cb.set_label("orbital character", fontsize=7.0, labelpad=2)
    cb.outline.set_linewidth(0.5)

    out_png, out_pdf = HERE / "after.png", HERE / "after.pdf"
    fig.savefig(out_png, dpi=450)
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_png} and {out_pdf}")


if __name__ == "__main__":
    main()
