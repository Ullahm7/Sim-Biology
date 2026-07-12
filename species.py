"""Species definitions for the gene circuit model."""

# State vector order
SPECIES = [
    "recA", "lexA", "TetR",
    "arcAB_mRNA", "arcAB",
    "ColicinE7_mRNA", "ColicinE7",
    "Im7_mRNA", "Im7",
    "TRAIL_mRNA", "TRAIL",
    "LysisProtein_mRNA", "LysisProtein",
]

IDX = {name: i for i, name in enumerate(SPECIES)}

# Genes under sulA promoter control (repressed by lexA)
SULA_GENES = ["ColicinE7", "Im7", "TRAIL", "LysisProtein"]
