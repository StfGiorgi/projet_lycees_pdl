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

couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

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
# figtext utilise des coordonnées entre 0 et 1 : 0.01 = 1 % de la largeur ou de la hauteur de la figure
plt.figtext(0.01, 0.01, "Source : DEPP, bac 2025 et IPS 2024-2025", fontsize=8)

plt.savefig("figures/nuage-ips-mentions.png")
plt.show()


# Tranches d'IPS
bornes = [0, 110, 125, 140, 200]

noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
synthese["tranche"] = pd.cut(synthese["ips_voie_gt"], bins=bornes, labels=noms)

moyennes = synthese.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print(tableau.round(1))
print(synthese.groupby(["tranche", "secteur"], observed=False).size().unstack())

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])

############################################################
# Ajouter les effectifs dans le graphique (public)
############################################################

FONTSIZE_EFFECTIFS = 8
ECART_RECTANGLE_EFFECTIF = 2
COLOR_EFFECTIFS = "black"
DECALAGE_EFFECTIFS_PRIVES = 0.25


ips_moyens_publics = tableau["public"].tolist()
effectifs_public = (
    synthese.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["public"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_publics, effectifs_public):
    plt.annotate(
        f"n={effectif}",
        (compteur, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1  # noqa: SIM113

############################################################
# Ajouter les effectifs dans le graphique (prive)
############################################################
ips_moyens_prives = tableau["privé sous contrat"].tolist()
effectifs_prives = (
    synthese.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["privé sous contrat"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_prives, effectifs_prives):
    plt.annotate(
        f"n={effectif}",
        (compteur - DECALAGE_EFFECTIFS_PRIVES, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1  # noqa: SIM113

plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
# figtext utilise des coordonnées entre 0 et 1 : 0.01 = 1 % de la largeur ou de la hauteur de la figure
plt.figtext(0.01, 0.01, "Source : DEPP, bac 2025 et IPS 2024-2025", fontsize=8)

plt.savefig("figures/tranches-ips.png")
plt.show()

print(tableau.round(1).fillna("Néant").to_markdown())
