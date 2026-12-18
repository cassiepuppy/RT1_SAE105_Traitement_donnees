
# 2008
tail -n+2 data/donnees_2008.csv | cut -d, -f 3,7,10 > data/filt_2008.csv

# 2016
tail -n+2 data/donnees_2016.csv | cut -d, -f 3,7,10 > data/filt_2016.csv

# 2021
tail -n+2 data/donnees_2021.csv | sed 's/;/,/g' | cut -d, -f 2,3,6 > data/filt_2021.csv # Incorrect pour l'instant, rajouter correspondance avec code INSEE

# 2023
tail -n+2 data/donnees_2023.csv | sed 's/;/,/g' | cut -d, -f 3,8,11 > data/filt_2023.csv

