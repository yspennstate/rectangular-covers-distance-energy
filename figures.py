"""The dimension bound 1 + 2 a / (1 - min(a, 1/4))."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "serif", "font.size": 9, "mathtext.fontset": "cm", "pdf.fonttype": 42})
a = np.linspace(0, 0.375, 200)
fig, ax = plt.subplots(figsize=(3.8, 2.5))
ax.plot(a, 1 + 2 * a / (1 - np.minimum(a, 0.25)), "k-")
ax.plot([0.25, 0.25], [1, 5 / 3], "k:", lw=0.8)
ax.plot([0, 0.5], [2, 2], "k--", lw=0.8)
ax.plot([0.25, 0.375], [5 / 3, 2], "ko", ms=3)
ax.set_xlim(0, 0.5)
ax.set_ylim(1, 2.1)
ax.set_xticks([0, 0.125, 0.25, 0.375, 0.5])
ax.set_xticklabels(["0", "1/8", "1/4", "3/8", "1/2"])
ax.set_xlabel(r"$\alpha$")
ax.set_ylabel("dimension bound")
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig_dimension.pdf"))
