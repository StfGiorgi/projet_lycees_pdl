# Analyse de l'IPS et des résultats au baccalauréat des lycées en Pays de la Loire
## Question étudiée

Existe-t-il des différences entre les lycées publics et les lycées privés sous contrat concernant l'IPS, le taux de mentions au baccalauréat et la valeur ajoutée des mentions en Pays de la Loire ?

## Données utilisées
- Jeu de données IPS
*Source : Ministère de l'Éducation nationale*

__Région : Pays de la Loire__\
Année scolaire : 2024-2025\
Variables utilisées :\
uai,\
secteur,\
ips_voie_gt.


- Jeu de données Résultats des lycées
*Source : Ministère de l'Éducation nationale*

Session du baccalauréat : 2025\
Variables utilisées :\
uai,\
taux_men_total,\
va_men_total.

*C:\projet_lycees_pdl\data\ips.csv*
*C:\projet_lycees_pdl\data\resultats.csv*


## Installation
```bash
pip install -r requirements.txt
```
## Lancement
```bash
uv run python main.py
```
## Préparation des données
1. Filtrage des années
```bash
ips = ips[ips["rentree_scolaire"] == "2024-2025"]
resultats = resultats[resultats["annee"] == 2025]
```
2. Jointure des fichiers
```bash
synthese = pd.merge(ips, resultats, on="uai", how="inner")
```
3. Valeurs manquantes

| Variable | Valeurs manquantes |
|---------------|----------------------:|
| ips_voie_gt | 53 |
| va_men_total | 3 |

Les lignes présentant des valeurs manquantes ont été supprimées avant les calculs

## Effectifs

| Étape | Nombre de Lycées |
|---------------|----------------------:|
| Avant jointure | 133 |
| Après jointure | 132 |
| Après suppression des valeurs manquantes | 129 |

## Résultats par secteur

| Secteur | Effectif | Taux de mentions moyen (%) | IPS moyen | Valeur ajoutée moyenne |
|---------|---------:|---------------------------:|----------:|-----------------------:|
| Public | 69 | 61.07 | 115.40 | -4.06 |
| Privé sous contrat | 60 | 72.98 | 126.09 | -1.67 |

## Corrélation entre l'IPS et le taux de mentions
```bash
correlation = synthese["ips_voie_gt"].corr(
    synthese["taux_men_total"])
```
Résultat :
| Indicateur | Valeur |
|------------|-------:|
| Corrélation IPS / taux de mentions | 0,675 |

## Taux de mentions moyen par tranche d'IPS
| tranche      |   privé sous contrat |   public |
|:-------------|---------------------:|---------:|
| moins de 110 |                 52.7 |     54.2 |
| 110 à 125    |                 72   |     62.3 |
| 125 à 140    |                 74.5 |     69.4 |
| plus de 140  |                 81.5 |     85   |

*Effectifs faibles à signaler pour certaines tranches d'IPS lorsque le nombre de lycées est réduit.*
## Effectifs
| tranche      |   privé sous contrat |   public |
|:-------------|---------------------:|---------:|
| moins de 110 |                    3 |       22 |
| 110 à 125    |                   27 |       36 |
| 125 à 140    |                   24 |       10 |
| plus de 140  |                    6 |        1 |

## figures
![Nuage de points](figures/nuage-ips-mentions.png)
![Figure en barres](figures/tranches-ips.png)

## Restitution
En Pays de la Loire, pour les 129 lycées généraux et technologiques de la rentrée 2024‑2025 et de la session 2025 du baccalauréat, les lycées privés sous contrat présentent un IPS moyen de 126,1 contre 115,4 dans le public et un taux moyen de mentions de 73,0 % contre 61,1 % ; à IPS comparable, les écarts de taux de mentions varient selon les tranches d'IPS et sont compris entre -3,5 et +9,7 points, tandis que la valeur ajoutée moyenne est de -1,7 point dans le privé contre -4,1 points dans le public.