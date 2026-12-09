import pandas as pd

ips = pd.read_csv(
    "ips_lycees_pays_de_la_loire.csv", sep=";", dtype={"uai": str, "ips_voie_gt": float}
)

resultats = pd.read_csv(
    "resultats_lycees_pays_de_la_loire.csv",
    sep=";",
    dtype={
        "uai": str,
        "taux_reu_total": float,
        "taux_men_total": float,
        "va_reu_total": float,
        "va_men_total": float,
    },
)
