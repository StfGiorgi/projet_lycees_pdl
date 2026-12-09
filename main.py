import pandas as pd

ips = pd.read_csv(
    r"C:\projet_lycees_pdl\data\ips_lycees_pays_de_la_loire.csv",
    sep=";",
    dtype={"uai": str, "ips_voie_gt": float},
)

resultats = pd.read_csv(
    r"C:\projet_lycees_pdl\data\resultats_lycees_pays_de_la_loire.csv",
    sep=";",
    dtype={
        "uai": str,
        "taux_reu_total": float,
        "taux_men_total": float,
        "va_reu_total": float,
        "va_men_total": float,
    },
)
# Garder uniquement la rentrée 2024-2025
ips = ips[ips["rentree_scolaire"] == "2024-2025"]

# Garder uniquement la session 2025
resultats = resultats[resultats["annee"] == 2025]

# Colonnes utiles
ips = ips[["uai", "secteur", "ips_voie_gt"]]

resultats = resultats[["uai", "taux_men_total", "va_men_total"]]

# Valeurs manquantes
print("Valeurs manquantes IPS")
print(ips.isna().sum())

print("\nValeurs manquantes RESULTATS")
print(resultats.isna().sum())

# Nombre de lycées avant jointure
print("\nNombre de lycées IPS :", len(ips))
print("Nombre de lycées RESULTATS :", len(resultats))

# Jointure sur UAI
synthese = pd.merge(ips, resultats, on="uai", how="inner")

# Nombre de lycées après jointure
print("Nombre de lycées après jointure :", len(synthese))

# Sauvegarde facultative
synthese.to_csv("synthese.csv", index=False)

print(synthese.head())
print(synthese.isna().sum())
synthese = synthese.dropna()
print("Nombre de lycées après suppression des valeurs manquantes :", len(synthese))
print(synthese["secteur"].value_counts())


stats_secteur = synthese.groupby("secteur").agg(
    nb_lycees=("uai", "count"),
    taux_mentions_moyen=("taux_men_total", "mean"),
    ips_moyen=("ips_voie_gt", "mean"),
    valeur_ajoutee_moyenne=("va_men_total", "mean"),
)

print(stats_secteur.round(2))

correlation = synthese["ips_voie_gt"].corr(synthese["taux_men_total"])

print("\nCorrélation IPS / taux de mentions")
print(round(correlation, 3))

import matplotlib.pyplot as plt

couleurs = {"public": "blue", "privé sous contrat": "red"}

for secteur in synthese["secteur"].unique():
    donnees = synthese[synthese["secteur"] == secteur]

    plt.scatter(
        donnees["ips_voie_gt"],
        donnees["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )

plt.title("IPS et taux de mentions")
plt.xlabel("IPS")
plt.ylabel("Taux de mentions (%)")
plt.legend()
plt.show()

print(stats_secteur.round(2))
print(round(correlation, 3))

# Tranches d'IPS
bornes = [0, 110, 125, 140, 200]

synthese["tranche_ips"] = pd.cut(synthese["ips_voie_gt"], bins=bornes)

stats_tranches = synthese.groupby(["tranche_ips", "secteur"], observed=True).agg(
    taux_mentions_moyen=("taux_men_total", "mean"), effectif=("uai", "count")
)

print(stats_tranches.round(1))

import matplotlib.pyplot as plt

graphique = (
    synthese.groupby(["tranche_ips", "secteur"], observed=True)
    .agg(taux_mentions_moyen=("taux_men_total", "mean"), effectif=("uai", "count"))
    .reset_index()
)

pivot = graphique.pivot(
    index="tranche_ips", columns="secteur", values="taux_mentions_moyen"
)

ax = pivot.plot(kind="bar", figsize=(8, 5))

for i, (_, ligne) in enumerate(graphique.iterrows()):
    ax.text(
        i // 2 + (-0.12 if ligne["secteur"] == "public" else 0.12),
        ligne["taux_mentions_moyen"] + 1,
        f"n={ligne['effectif']}",
        ha="center",
    )

plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen (%)")
plt.legend(title="Secteur")
plt.tight_layout()
plt.show()
