"""Simulation runner for the gene circuit model."""

import numpy as np
from scipy.integrate import solve_ivp

from .species import SPECIES
from .parameters import PARAMETERS, SCENARIOS
from .kinetics import odes


def simulate(scenario="activated", t_end=7200.0, n_points=500, parameters=None):
    """
    Run the ODE simulation for a given scenario ("dormant" or "activated").
    t_end defaults to 7200s (2 hours), matching the paper's simulation window.
    Returns (t, y) arrays.
    """
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario '{scenario}', choose from {list(SCENARIOS)}")

    p = parameters or PARAMETERS
    ic = {name: 0.0 for name in SPECIES}
    ic.update(SCENARIOS[scenario])

    y0 = np.array([ic[name] for name in SPECIES])
    t_eval = np.linspace(0, t_end, n_points)

    sol = solve_ivp(
        fun=lambda t, y: odes(t, y, p),
        t_span=(0, t_end),
        y0=y0,
        t_eval=t_eval,
        method="LSODA",
        rtol=1e-8,
        atol=1e-14,
    )
    return sol.t, sol.y


def to_uM(molar_conc):
    """Convert a concentration from M to uM for readability."""
    return molar_conc * 1e6
