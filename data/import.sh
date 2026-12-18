#! /bin/bash
# Author : cassie
#
# Importing and pre-processing the csv files into a simpler dataset
#
shopt -u nullglob

#wget https://www.data.gouv.fr/api/1/datasets/r/40c47eaf-09

### Import des jeux de données
DATA=(
    "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/QUOT/Q_89_previous-1950-2024_RR-T-Vent.csv.gz"
    "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/QUOT/Q_21_previous-1950-2024_RR-T-Vent.csv.gz"
)

for item in "${DATA[@]}"
do 
    echo "Downloading $item"
    curl -# -O $item
done


### File processing (unzipping, selecting relevant fields & cleaning up)
for file in Q_*RR-T-Vent.csv.gz
do
    echo "Processing $file"
    gunzip -f $file
    tail -n+2 ${file%.csv.gz}.csv  | cut -d\; -f 2,3,4,6,7 > processed_${file%.csv.gz}.csv
    rm ${file%.csv.gz}.csv
done



