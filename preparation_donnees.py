import pandas as pd

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
)

ips = pd.read_csv(
    "data/fr-en-ips-lycees-ap2023.csv",
    sep=";",
)

resultats_pdl = resultats[resultats["libelle_region"] == "PAYS DE LA LOIRE"]

ips_pdl = ips[ips["region_academique"] == "PAYS DE LA LOIRE"]

resultats_pdl.to_csv("resultats_lycees_pays_de_la_loire.csv", sep=";", index=False)

ips_pdl.to_csv("ips_lycees_pays_de_la_loire.csv", sep=";", index=False)

ips = pd.read_csv("ips_lycees_pays_de_la_loire.csv", sep=";", dtype={"uai": "str"})

resultats = pd.read_csv(
    "resultats_lycees_pays_de_la_loire.csv", sep=";", dtype={"uai": "str"}
)

# Colonnes IPS
ips = ips[
    [
        "uai",
        "nom_de_l_etablissement",
        "rentree_scolaire",
        "secteur",
        "ips_voie_gt",
    ]
]

# Colonnes résultats
resultats = resultats[
    [
        "uai",
        "annee",
        "taux_reu_total",
        "taux_men_total",
        "va_reu_total",
        "va_men_total",
    ]
]
ips.to_csv("ips.csv", index=False)
resultats.to_csv("resultats.csv", index=False)
