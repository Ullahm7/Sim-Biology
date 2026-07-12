"""
Run both scenarios (dormant / activated) and save plots into the plots/
folder, matching the 3-panel layout used in the paper's Figures 5 and 6.

Usage:
    python run_plots.py
"""

import os
import matplotlib.pyplot as plt

from circuit import simulate, IDX

PLOTS_DIR = "plots"

SET1 = ["arcAB_mRNA", "arcAB", "TetR"]
SET2 = ["ColicinE7", "LysisProtein", "Im7", "TRAIL",
        "ColicinE7_mRNA", "TRAIL_mRNA", "LysisProtein_mRNA", "Im7_mRNA"]
SET3 = ["recA", "lexA"]


def plot_scenario(scenario):
    t, y = simulate(scenario=scenario, t_end=7200.0)
    t_hours = t / 3600.0

    fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)

    for name in SET1:
        axes[0].plot(t_hours, y[IDX[name]] * 1e6, label=name)
    axes[0].set_ylabel("Conc (uM)")
    axes[0].set_title(f"Set 1: pTet-controlled ({scenario})")
    axes[0].legend(fontsize=8, ncol=2)

    for name in SET2:
        axes[1].plot(t_hours, y[IDX[name]] * 1e6, label=name)
    axes[1].set_ylabel("Conc (uM)")
    axes[1].set_title("Set 2: sulA-controlled therapeutic genes")
    axes[1].legend(fontsize=8, ncol=2)

    for name in SET3:
        axes[2].plot(t_hours, y[IDX[name]] * 1e6, label=name)
    axes[2].set_ylabel("Conc (uM)")
    axes[2].set_xlabel("Time (hours)")
    axes[2].set_title("Set 3: SOS response (RecA / LexA)")
    axes[2].legend(fontsize=8)

    fig.tight_layout()
    outfile = os.path.join(PLOTS_DIR, f"simulation_{scenario}.png")
    fig.savefig(outfile, dpi=150)
    plt.close(fig)
    print(f"Saved {outfile}")


if __name__ == "__main__":
    os.makedirs(PLOTS_DIR, exist_ok=True)
    for scenario in ("dormant", "activated"):
        plot_scenario(scenario)
