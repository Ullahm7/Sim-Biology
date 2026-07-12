"""ODE right-hand side for the gene circuit model."""

import numpy as np

from .species import IDX, SULA_GENES


def hill_repression(regulator, K, H):
    """Repression Hill function: rate multiplier in [0, 1]."""
    return 1.0 / (1.0 + (regulator / K) ** H)


def odes(t, y, p):
    """Right-hand side of the ODE system: dy/dt = f(t, y)."""
    dydt = np.zeros_like(y)

    recA = y[IDX["recA"]]
    lexA = y[IDX["lexA"]]
    tetR = y[IDX["TetR"]]

    Vmax = p["Vmax_cleavage"]
    Km = p["Km_cleavage"]
    k_tr = p["k_tr"]
    k_tl = p["k_tl"]
    kl_mRNA = p["kl_mRNA"]
    kl_prot = p["kl_prot"]
    K = p["K_dissociation"]
    H = p["H"]
    recA_ref = p["recA_ref"]

    # recA: degradation only (no nirB transcription rate is quantified
    # in the paper, so recA level is set per-scenario as an initial value)
    dydt[IDX["recA"]] = -kl_prot * recA

    # TetR: degradation only (same reasoning as recA)
    dydt[IDX["TetR"]] = -kl_prot * tetR

    # lexA: degraded + cleaved by recA via Michaelis-Menten kinetics.
    # Cleavage rate is scaled by recA relative to the "activated" reference
    # level, per the paper's own statement that a 10-fold recA increase
    # drives up the cleavage rate (see README for details).
    cleavage_rate = Vmax * (recA / recA_ref) * lexA / (Km + lexA)
    dydt[IDX["lexA"]] = -kl_prot * lexA - cleavage_rate

    # arcAB: transcription repressed by TetR via pTet promoter
    rate_arcAB_tx = k_tr * hill_repression(tetR, K, H)
    dydt[IDX["arcAB_mRNA"]] = rate_arcAB_tx - kl_mRNA * y[IDX["arcAB_mRNA"]]
    dydt[IDX["arcAB"]] = k_tl * y[IDX["arcAB_mRNA"]] - kl_prot * y[IDX["arcAB"]]

    # sulA-controlled genes: transcription repressed by lexA
    rate_tx = k_tr * hill_repression(lexA, K, H)
    for gene in SULA_GENES:
        mrna_idx = IDX[f"{gene}_mRNA"]
        prot_idx = IDX[gene]
        dydt[mrna_idx] = rate_tx - kl_mRNA * y[mrna_idx]
        dydt[prot_idx] = k_tl * y[mrna_idx] - kl_prot * y[prot_idx]

    return dydt
