
# 2008
tail -n+2 donnees_2008.csv | cut -d, -f 3,7,10 > filt_2008.csv

# 2016
tail -n+2 donnees_2016.csv | cut -d, -f 3,7,10 > filt_2016.csv

# 2021
tail -n+2 donnees_2021.csv | sed 's/;/,/g' | cut -d, -f 2,3,6 > filt_2021.csv # it bwokie :c (just add an INSEE code comparison + replace DELIM)

# 2023
tail -n+2 donnees_2023.csv | cut -d, -f 3,8,11 > filt_2023.csv

