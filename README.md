# Dual-Action Cancer Therapy Circuit

Standalone Python reproduction of the SimBiology model from **"Dual Action Against Cancer: E. coli as Transport Vessel for TRAIL and Colicin Delivery to Solid Tumors"**.

No MATLAB or SimBiology installation required — pure Python (NumPy + SciPy).

## The Circuit

Engineered *E. coli* K-12 designed to migrate into hypoxic solid-tumor regions and release two anticancer agents:

- **Colicin E7** — bactericidal protein with selective cytotoxicity toward tumor cells
- **TRAIL** — cytokine that induces apoptosis via tumor-specific death receptors (DR4/DR5)
- **Im7** — immunity protein that protects the bacterium from its own Colicin E7
- **Lysis Protein** — triggers cell lysis to release the payload

### Regulatory logic

1. **pTet promoter** (repressed by TetR, de-repressed by anhydrotetracycline) drives **arcAB** expression, shifting the cell toward anaerobic respiration in the hypoxic tumor environment.
2. Low oxygen pressure activates **recA** via the nirB promoter (SOS response).
3. **RecA cleaves LexA** (Michaelis-Menten kinetics) — this is the trigger step.
4. **LexA normally represses the sulA promoter**, which controls Colicin E7, Im7, TRAIL, and Lysis Protein. As LexA is cleaved, this repression lifts and the therapeutic genes are transcribed.

Two scenarios are simulated, matching the paper's Figures 5 and 6:

| Scenario | Condition | recA | TetR |
|---|---|---|---|
| `dormant` | Aerobic, pre-SOS (Figure 5) | 0.1 µM | 1 µM (repressing) |
| `activated` | Anaerobic + aTc-induced, post-SOS (Figure 6) | 1 µM (10-fold ↑) | 0 M |

## Parameters (taken directly from the paper)

| Parameter | Value | Source |
|---|---|---|
| Vmax (RecA cleavage of LexA) | 5.7×10⁻⁸ M/s | Weinstock et al. 1981 (RecA-catalyzed NTP hydrolysis), as cited in the paper |
| Km (RecA cleavage of LexA) | 5×10⁻⁵ M | same |
| k_tr (transcription constant) | 5×10⁻⁹ M/s | sulA promoter characterization |
| k_tl (translation constant) | 1×10⁻⁴ M/s | same |
| mRNA degradation (all genes) | 1×10⁻³ /s | assumed uniform across agents  |
| Protein degradation (all genes) | 1×10⁻⁵ /s | assumed uniform across agents |
| K (Hill dissociation constant) | 1×10⁻⁹ M | stated in the research |
| Hill coefficient (H) | 2 | stated in the research |
| Initial recA (dormant) | 0.1 µM | stated in the research |
| Initial recA (activated) | 1 µM (10× dormant) | stated in the research |
| Initial lexA | 2 µM (~1000 molecules/cell) | Jones & Uphoff, as cited in the research |
| Simulation window | 2 hours (7200 s) | stated in the research (binding at ~2h, apoptosis by ~24h) |

## Modeling Choices Not Fully Specified in the Research

The report documents the reaction scheme and most rate constants, but a few things aren't explicitly quantified in the text — these were filled in as reasonable, clearly-labeled assumptions:

- **RecA/TetR production rates**: nirB-driven recA transcription and pTet-driven arcAB transcription qualitatively, but doesn't give a nirB transcription rate constant. Rather than inventing one, recA and TetR levels are set directly as initial conditions per scenario, with only first-order degradation applied afterward.
- **RecA-scaled cleavage rate**: "recA increasing 10-fold "increase[s] the rate of cleavage of lexA," so the Michaelis-Menten cleavage rate here is scaled proportionally to the recA level (relative to the 1 µM "activated" reference) rather than treating Vmax as fixed regardless of recA concentration. This lives in `circuit/parameters.py` as `recA_ref`.
- **TetR "dormant" level**: 1 µM was used as a level sufficient to fully repress pTet, given the Hill dissociation constant K = 1 nM.
- **TRAIL ng/mL threshold**: correspondence (10–100 ng/mL ≈ 0.51–5.1 µM for TRAIL, MW 19.6 kDa) doesn't reconcile dimensionally when checked directly — it comes out roughly 1000× off. Rather than silently correcting or guessing at the intended conversion, this port reports concentrations in µM only and lets you cross-check against the paper's stated threshold as-is.

## Project Structure

```
.
├── circuit/                        # Core model package
│   ├── __init__.py                 # Public API
│   ├── species.py                  # Species list and index mapping
│   ├── parameters.py               # Kinetic parameters and scenario initial conditions
│   ├── kinetics.py                 # ODE right-hand side (reaction rate equations)
│   └── simulator.py                # ODE integration wrapper
├── plots/                           # Regenerated each time you run run_plots.py (gitignored)
├── simulation_dormant.png           # Static demo image (tracked in git)
├── simulation_activated.png         # Static demo image (tracked in git)
├── run_summary.py                   # Prints final concentrations for both scenarios
├── run_plots.py                     # Runs simulations and saves plots/ (also refresh the root PNGs manually if the model changes)
├── requirements.txt
├── .gitignore
└── README.md
```

`plots/` is where `run_plots.py` writes its output, and it's gitignored since it's reproducible from the code. The two PNGs at the repo root (`simulation_dormant.png`, `simulation_activated.png`) are tracked as static preview images so they render on the GitHub repo page — copy the latest versions up from `plots/` after running `run_plots.py` if you change the model.

## Demo Output

**Dormant (pre-SOS, aerobic):**

![Dormant scenario](simulation_dormant.png)

**Activated (post-SOS, anaerobic + aTc-induced):**

![Activated scenario](simulation_activated.png)

## Setup

```bash
python -m venv venv
source venv/bin/activate      # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Usage

```bash
python run_summary.py    # prints final concentrations for both scenarios
python run_plots.py      # saves plots/simulation_dormant.png and plots/simulation_activated.png
```

Or use the package directly in your own scripts:

```python
from circuit import simulate, IDX, to_uM

t, y = simulate(scenario="activated", t_end=7200.0)
print(to_uM(y[IDX["TRAIL"], -1]), "uM TRAIL at 2 hours")
```

## Results Summary

In the `activated` scenario, LexA is cleaved and falls from 2 µM toward zero within roughly the first hour, after which ColicinE7, TRAIL, Im7, and Lysis Protein transcription ramps up — consistent with the paper's own reported ~1.66h derepression time. In the `dormant` scenario, TetR keeps arcAB off and LexA stays high enough that therapeutic gene expression remains orders of magnitude lower, consistent with the paper's "no production" description for the pre-SOS state.
