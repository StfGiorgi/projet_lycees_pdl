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
