#! /bin/bash
# Importing and pre-processing the csv files into a lighter dataset
#
#
shopt -u nullglob

#wget https://www.data.gouv.fr/api/1/datasets/r/40c47eaf-09

DATA=(
    "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/QUOT/Q_89_previous-1950-2024_RR-T-Vent.csv.gz"
)


for item in "${DATA[@]}"
do 
    echo "bleh"
   curl -O $item
done

for file in *RR-T-Vent.csv
do
    echo "Processing $file"
    gunzip -f $file
    tail -n+2 $file  | cut -d\; -f 2,3,4,6,7 > processed_$file
done



