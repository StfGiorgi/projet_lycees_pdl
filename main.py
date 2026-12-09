import pandas as pd

ips = pd.read_csv("ips_lycees_pays_de_la_loire.csv", sep=";", dtype={"uai": "str"})

resultats = pd.read_csv(
    "resultats_lycees_pays_de_la_loire.csv", sep=";", dtype={"uai": "str"}
)

# Colonnes IPS
ips = ips[
    [
        "uai",
        "nom_de_l_etablissement",
        "secteur",
        "ips_etab",
    ]
]

# Colonnes résultats
resultats = resultats[
    [
        "uai",
        "taux_reu_total",
        "taux_men_total",
        "va_reu_total",
        "va_men_total",
    ]
]
ips.to_csv("ips.csv", index=False)
resultats.to_csv("resultats.csv", index=False)
ips = pd.read_csv("ips.csv", dtype={"uai": str})
resultats = pd.read_csv("resultats.csv", dtype={"uai": str})
