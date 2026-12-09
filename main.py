import pandas as pd

ips = pd.read_csv("ips.csv", dtype={"uai": str, "ips_voie_gt": float})
resultats = pd.read_csv(
    "resultats.csv",
    dtype={
        "uai": str,
        "taux_reu_total": float,
        "taux_men_total": float,
        "va_reu_total": float,
        "va_men_total": float,
    },
)
print(ips.shape)
print(resultats.shape)
