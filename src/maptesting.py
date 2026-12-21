"""
Authors : cassie
Date : 2026-12-21

Testing mapping using matplotlib
"""

import csv
import matplotlib.pyplot as plt
from collections import OrderedDict 

data=[]

### Importing data from csv file
### TODO : Importing in a dictionary with nested keys
#for file in "../data/":

with open('../data/processed_Q_89_previous-1950-2024_RR-T-Vent.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        data.append(row)

print(data)

### Selecting station
def dict_formatting(list) -> dict:
    stat_list = {}
    for line in list:


"""
stat_list = {}
for line in data: # try to use dict.extend method (fasterrrr)
"""
##### example line : ['VINCELLES', '47.705167', '3.624833', '20181230', '1.0']

test_dict = {
        "ALOXE CORTON" :[47.069000,4.861500,19570101,0.0] # stationname, lat, long, date, pluv_mm
            }


fig,ax = plt.subplots()
fig.suptitle("Stations")
fig.tight_layout()
ax.plot(47.069000,4.861500, label="ALOXE CORTON", ls="", marker="o")
plt.show()
