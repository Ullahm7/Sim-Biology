"""
Print final concentrations for both scenarios (dormant / activated).

Usage:
    python run_summary.py
"""

from circuit import simulate, to_uM, SPECIES, IDX

if __name__ == "__main__":
    for scenario in ("dormant", "activated"):
        t, y = simulate(scenario=scenario)
        print(f"\n=== Scenario: {scenario} (t = {t[-1]:.0f}s = {t[-1]/3600:.2f}h) ===")
        print(f"{'Species':22s} {'Final conc (M)':>16s}")
        print("-" * 40)
        for i, name in enumerate(SPECIES):
            print(f"{name:22s} {y[i, -1]:16.4e}")

        trail_final = y[IDX["TRAIL"], -1]
        print(f"\nFinal TRAIL: {trail_final:.4e} M ({to_uM(trail_final):.4f} uM)")
        print("Therapeutic threshold per paper: 0.51-5.1 uM (~10-100 ng/mL)")
