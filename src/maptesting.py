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


### Selecting station
def dict_formatting(list):
    stat_list = {}
    for line in list:
        stat_list.setdefault(line[0], {"lat" :float(line[1]),"long": float(line[2]), "date" :{}})
#       stat_list[line[0]]["date"].extend({float(line[3]): float(line[4])})
        print(stat_list[line[0]]["date"])
    print(stat_list)
    return stat_list

station_data = dict_formatting(data)

"""
stat_list = {}
for line in data: # try to use dict.extend method (fasterrrr)
##### example line : ['VINCELLES', '47.705167', '3.624833', '20181230', '1.0']

test_dict = {
        "ALOXE CORTON" :[47.069000,4.861500,19570101,0.0] # stationname, lat, long, date, pluv_mm
            }
            """

fig,ax = plt.subplots()
fig.suptitle("Stations")
fig.tight_layout()
for keys in station_data: ax.plot(station_data[keys]["lat"],station_data[keys]["long"], marker=".", color="blue")
plt.show()

