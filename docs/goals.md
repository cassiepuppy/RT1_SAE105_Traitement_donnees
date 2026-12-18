# Objectifs du projet :
- Pluviométrie moyenne sur une durée et zone paramétrable (Données Météo-France)
- Carte générée automatiquement (OSM?)


# Objectifs additionels :
- Récupération des données avec API


## Outils :
- python
- pyplot (carte avec heatmap superposée ?)
- jeux de données Météo-France ([climatologiques quotidiennes](https://meteo.data.gouv.fr/datasets/donnees-climatologiques-de-base-quotidiennes)). 


## Données :
- Période : 1950-2024
- Fréquence : quotidienne
- Paramètres nécessaires :
    - `RR` : Pluviométrie quotidienne
    - `LAT`, `LON` :Position GPS
    - `AAAAMMJJ` : Date ISO 
    - `NOM_USUEL` : Nom de la station (affichage sur la carte?)
- Pré-traitement des données (sélection des paramètres nécessaires uniquement).
