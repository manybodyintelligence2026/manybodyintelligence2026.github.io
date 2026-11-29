"""AFTER demo (Option 2): spectral function A(k, w), the EDC at k_F, and the Fermi surface.

Same correlated 2D metal model as before.py (sampled more finely), built with `/figure-style` +
`/render-and-look`:
- APS double-column canvas (178 x 82 mm), mbi.mplstyle fonts; all three panels share one height.
- Crameri `lipari` with a square-root (power 0.5) norm: the quasiparticle band is not clipped and the
  incoherent weight is still visible. Fine k and omega grids with Gouraud shading, so no pixel steps.
- Bare band (dashed) against the renormalised quasiparticle band; both cross E_F at the same k_F
  (Luttinger), which the figure lets you check.
- EDC at k_F on the same energy axis, with the incoherent part magnified x10.
- Equal-aspect Fermi surface with the path and the k_F point found from the bare band's zero.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, PowerNorm

from before import synthesize_spectral_and_fs

HERE = Path(__file__).resolve().parent
STYLE = HERE.parents[1] / "skills" / "figure-style" / "mbi.mplstyle"
SCM_ROOT = Path(os.environ.get("SUPERSOLIDPHONONS_SCM_ROOT", r"D:\[Colormaps]"))
MM = 1.0 / 25.4
LBL = dict(fontsize=8.6, fontweight="bold", va="bottom", ha="left")
N = 420


def load_crameri(name: str) -> LinearSegmentedColormap:
    f = SCM_ROOT / name / f"{name}.txt"
    if f.exists():
        arr = np.loadtxt(f)
        return LinearSegmentedColormap.from_list(name, arr, N=len(arr))
    return plt.get_cmap("cividis")


def main() -> None:
    plt.style.use(STYLE)
    lipari = load_crameri("lipari")
    s, w, eb_path, A_kw, k2d, A_fs, _kf, _kxf, _kyf, _edc = synthesize_spectral_and_fs(n=N, nw=900, nk2=700)

    # k_F on the M -> Gamma segment, from the bare band's zero (linear interpolation)
    ss, ee = s[2 * N:], eb_path[2 * N:]
    i = int(np.where(np.sign(ee[:-1]) != np.sign(ee[1:]))[0][0])
    s_kf = ss[i] - ee[i] * (ss[i + 1] - ss[i]) / (ee[i + 1] - ee[i])
    k_kf = 3.0 - s_kf                       # kx = ky = (3 - s) pi on this segment, in units of pi/a
    edc = A_kw[:, int(np.argmin(np.abs(s - s_kf)))]

    W, H = 178 * MM, 82 * MM
    b, h = 0.15, 0.71                        # shared bottom and height (figure fraction)
    side = h * H / W                         # width that makes panel c square at the same height
    fig = plt.figure(figsize=(W, H))
    ax1 = fig.add_axes([0.068, b, 0.335, h])
    ax2 = fig.add_axes([0.413, b, 0.088, h], sharey=ax1)
    ax3 = fig.add_axes([0.56, b, side, h])
    cax = fig.add_axes([0.56 + side + 0.014, b, 0.012, h])

    norm = PowerNorm(gamma=0.5, vmin=0.0, vmax=float(A_kw.max()))
    im = ax1.pcolormesh(s, w, A_kw, cmap=lipari, norm=norm, shading="gouraud", rasterized=True)
    ax1.plot(s, eb_path, color="white", lw=0.8, ls=(0, (3.5, 2.2)), alpha=0.85, zorder=3)
    ax1.axhline(0.0, color="white", lw=0.6, ls=":", alpha=0.8, zorder=4)
    for xt in (1.0, 2.0):
        ax1.axvline(xt, color="white", lw=0.45, alpha=0.25, zorder=3)
    ax1.plot([s_kf], [0.0], marker="o", ms=4.2, mfc="#F6D7B0", mec="#1E1D1B", mew=0.6, zorder=6)
    ax1.text(s_kf + 0.09, 0.14, r"$k_F$", color="white", fontsize=7.6, ha="left", va="bottom")   # clear of both bands
    ia = int(0.62 * N)
    ax1.annotate("bare band", xy=(s[ia], eb_path[ia]), xytext=(0.95, -1.05),
                 color="white", fontsize=7.0, ha="left", va="center",
                 arrowprops=dict(arrowstyle="-", color="white", lw=0.6, shrinkA=1, shrinkB=1))
    ax1.text(0.08, -1.88, "incoherent weight", color="#F6DFC6", fontsize=7.0, ha="left", va="center")
    ax1.set_xlim(0, 3); ax1.set_ylim(w[0], w[-1])
    ax1.set_xticks([0, 1, 2, 3], [r"$\Gamma$", r"$\mathrm{X}$", r"$\mathrm{M}$", r"$\Gamma$"])
    ax1.set_ylabel(r"Energy $\omega$ (eV)")
    ax1.text(0.0, 1.035, r"a   Spectral function $A(\mathbf{k},\omega)$", transform=ax1.transAxes, **LBL)

    # b: EDC at k_F on the same energy axis; incoherent part magnified x10
    c_line = tuple(lipari(0.22)[:3])
    c_fill = tuple(lipari(0.72)[:3])
    ax2.axhline(0.0, color="#6A645C", lw=0.55, ls=":")
    ax2.fill_betweenx(w, 0, edc, color=c_fill, alpha=0.5, lw=0)
    ax2.plot(edc, w, color=c_line, lw=1.0)
    low = w < -0.35
    ax2.plot(10 * edc[low], w[low], color=c_line, lw=0.8, ls=(0, (2.5, 1.6)))
    ax2.text(10 * edc[low].max() + 0.15, -1.42, r"$\times 10$", color=c_line, fontsize=6.8, va="center")
    ax2.set_xlim(0, float(edc.max()) * 1.12)
    ax2.set_xticks([])
    ax2.tick_params(axis="y", labelleft=False)
    ax2.set_xlabel(r"EDC at $k_F$")
    ax2.text(0.0, 1.035, "b", transform=ax2.transAxes, **LBL)

    # c: Fermi surface, square, with the path and k_F
    ax3.pcolormesh(k2d / np.pi, k2d / np.pi, A_fs, cmap=lipari,
                   norm=PowerNorm(gamma=0.5, vmin=0.0, vmax=float(A_fs.max())), shading="gouraud", rasterized=True)
    ax3.plot([0, 1, 1, 0], [0, 0, 1, 0], color="white", lw=0.8, alpha=0.85)
    ax3.plot([k_kf], [k_kf], marker="o", ms=4.2, mfc="#F6D7B0", mec="#1E1D1B", mew=0.6, zorder=6)
    ax3.text(0.04, -0.13, r"$\Gamma$", color="white", fontsize=7.5)
    ax3.text(0.88, -0.13, r"$\mathrm{X}$", color="white", fontsize=7.5)
    ax3.text(0.86, 0.955, r"$\mathrm{M}$", color="white", fontsize=7.5, ha="right", va="center")
    ax3.annotate(r"$k_F$", xy=(k_kf, k_kf), xytext=(0.17, 0.66), color="white", fontsize=7.5, ha="right", va="center",
                 arrowprops=dict(arrowstyle="-", color="white", lw=0.6, shrinkA=1, shrinkB=4))
    ax3.set_xlim(-1, 1); ax3.set_ylim(-1, 1); ax3.set_aspect("equal")
    ax3.set_xticks([-1, 0, 1], [r"$-\pi$", "0", r"$\pi$"])
    ax3.set_yticks([-1, 0, 1], [r"$-\pi$", "0", r"$\pi$"])
    ax3.set_xlabel(r"$k_x a$"); ax3.set_ylabel(r"$k_y a$", labelpad=1)
    ax3.text(0.0, 1.035, r"c   Fermi surface, $\omega = 0$", transform=ax3.transAxes, **LBL)

    cb = fig.colorbar(im, cax=cax)
    cb.set_ticks([0, norm.vmax]); cb.set_ticklabels(["0", "max"])
    cb.set_label(r"$A(\mathbf{k},\omega)$, square-root scale", fontsize=7.0, labelpad=1)
    cb.ax.tick_params(labelsize=6.8, length=2.0, width=0.5, pad=2)
    cb.outline.set_linewidth(0.5)

    out_png, out_pdf = HERE / "after.png", HERE / "after.pdf"
    fig.savefig(out_png, dpi=450)
    fig.savefig(out_pdf, dpi=450)
    plt.close(fig)
    print(f"Wrote {out_png} and {out_pdf}; k_F = ({k_kf:.3f}, {k_kf:.3f}) pi/a")


if __name__ == "__main__":
    main()
