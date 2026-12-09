# Analyse des résultats des lycées en Pays de la Loire
## Objectif du projet
L'objectif de ce projet est d'étudier l'existence d'éventuelles différences entre les lycées publics et les lycées privés sous contrat de la région Pays de la Loire.

Pour cela, deux jeux de données issus du ministère de l'Éducation nationale sont exploités :

les indicateurs de position sociale (IPS) des lycées ;
les indicateurs de résultats des lycées (taux de réussite, taux de mentions et valeur ajoutée).
L'analyse vise à répondre à la question suivante :

Les lycées privés obtiennent-ils de meilleurs résultats que les lycées publics, et dans quelle mesure ces résultats peuvent-ils être expliqués par le profil social des élèves ?

## Préparation des données
Les fichiers d'origine ont été filtrés afin de ne conserver que les établissements de la région Pays de la Loire.

Seules les variables utiles à l'étude ont été conservées.

## Données IPS
Colonnes conservées :
rentree_scolaire : pour l'année scolaire demandée
uai : identifiant unique de l'établissement
nom_de_l_etablissement
secteur (public ou privé sous contrat)
ips_etab : indice de position sociale moyen des élèves

## Données de résultats
Colonnes conservées :
annee = pour l'année civile de calcul
uai : identifiant unique de l'établissement
taux_reu_total : taux de réussite au baccalauréat
taux_men_total : taux de mentions au baccalauréat
va_reu_total : valeur ajoutée du taux de réussite
va_men_total : valeur ajoutée du taux de mentions

## Méthodologie
Importation et nettoyage des données.
Sélection des colonnes nécessaires à l'étude.
Jointure des deux jeux de données à l'aide de la clé uai.
Comparaison des lycées publics et privés :
IPS moyen ;
taux de réussite moyen ;
taux de mentions moyen ;
valeur ajoutée moyenne.
Réalisation de graphiques et calculs statistiques afin d'identifier d'éventuelles différences entre les deux secteurs.

Technologies utilisées
Python
Pandas
Matplotlib (visualisations)
VS Code
## Résultat attendu
Ce projet doit permettre de déterminer :

si les lycées privés présentent de meilleurs résultats que les lycées publics ;
si ces écarts restent présents après prise en compte du profil social des élèves via l'IPS ;
quels indicateurs sont les plus liés à la réussite scolaire dans la région Pays de la Loire.