Sujet étudié : **Evolution de la population des communes de l'Yonne**

Pré-traitement bash : selection des colonnes qui nous intéressent (Département, commune, population totale) & conversion des formats csv vers un format unifié (séparateur `,`).

Import des fichiers ainsi obtenus, on récupère les données des 4 années dans une liste de listes (indice 0 → 2008, indice 1 → 2016, etc)

On a ensuite un traitement des années individuellement, on garde seulement les lignes (`commune, population`) se situant dans le département de l'Yonne.
(Étape à ajouter : convertir les nombres en `int`)

On fait ensuite une somme de la population du département : 
![[SAE/SAE1.05_Traitement_donnees/TP/TP1/Figure_1.png]]
