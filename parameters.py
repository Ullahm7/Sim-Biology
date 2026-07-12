"""
Kinetic parameters and scenario initial conditions.

All values are taken directly from the Materials and Methods / Results and
Discussion sections of "Dual Action Against Cancer: E. coli as Transport
Vessel for TRAIL and Colicin Delivery to Solid Tumors" (IBEHS 2P03,
Milestone 5, Group 36). See README.md for the full parameter table,
citations, and modeling assumptions.
"""

PARAMETERS = {
    # Michaelis-Menten kinetics for recA cleavage of lexA (SOS response)
    # Experimentally determined from RecA-catalyzed NTP hydrolysis
    # (Weinstock et al. 1981, cited in the paper as ref [24])
    "Vmax_cleavage": 5.7e-8,   # M/s
    "Km_cleavage": 5e-5,       # M

    # Mass-action transcription (Hill-repressed) and translation constants,
    # assumed identical across all genes per the paper's stated methodology
    "k_tr": 5e-9,              # M/s, transcription constant (sulA-based, ref [26])
    "k_tl": 1e-4,              # M/s, translation constant (ref [26])
    "kl_mRNA": 1e-3,           # 1/s, mRNA degradation (all agents)
    "kl_prot": 1e-5,           # 1/s, protein degradation (all agents)

    # Hill repression parameters
    "K_dissociation": 1e-9,    # M, equilibrium dissociation constant
    "H": 2,                    # Hill coefficient

    # Reference recA level at which Vmax_cleavage applies at full strength
    # (see README "Modeling Choices Not Fully Specified in the Paper")
    "recA_ref": 1.0e-6,        # M
}

# Initial conditions for each scenario, taken directly from the paper
SCENARIOS = {
    "dormant": {
        # Figure 5: aerobic, pre-SOS. recA at baseline, lexA fully
        # repressing, TetR high (repressing arcAB / no aTc induction yet).
        "recA": 0.1e-6,     # M (0.1 uM)
        "lexA": 2.0e-6,     # M (~1000 molecules/cell, ref [28])
        "TetR": 1.0e-6,     # M, assumed high enough to fully repress pTet
                            # (not explicitly quantified in the paper)
    },
    "activated": {
        # Figure 6: anaerobic + aTc-induced, post-SOS.
        # recA increases 10-fold; TetR assumed 0 M per the paper's own
        # figure caption ("TetR assumed 0M for anaerobic respiration").
        "recA": 1.0e-6,     # M (10-fold increase, as stated in the paper)
        "lexA": 2.0e-6,     # M
        "TetR": 0.0,        # M
    },
}
