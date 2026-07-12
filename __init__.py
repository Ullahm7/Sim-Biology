"""
E. coli Dual-Action Cancer Therapy Circuit — SimBiology Model Port

Faithful Python reproduction of the SimBiology model described in:
"Dual Action Against Cancer: E. coli as Transport Vessel for TRAIL and
Colicin Delivery to Solid Tumors" (IBEHS 2P03, Milestone 5, Group 36).

See README.md at the repo root for the full circuit description,
parameter table, and modeling assumptions.
"""

from .species import SPECIES, IDX, SULA_GENES
from .parameters import PARAMETERS, SCENARIOS
from .kinetics import hill_repression, odes
from .simulator import simulate, to_uM

__all__ = [
    "SPECIES", "IDX", "SULA_GENES",
    "PARAMETERS", "SCENARIOS",
    "hill_repression", "odes",
    "simulate", "to_uM",
]
