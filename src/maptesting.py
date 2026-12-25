"""
Authors : cassie
Date : 2026-12-21

Testing mapping using matplotlib
"""

import csv
import matplotlib.pyplot as plt
from matplotlib import ticker

data=[]

### Importing data from csv file
### DONE : Importing stations with their position on a map
### TODO : Importing data in a dictionnary


#for file in "../data/":
with open('../data/processed_Q_89_previous-1950-2024_RR-T-Vent.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        data.append(row)


### Selecting station
def dict_formatting(list):
    stat_list = {}
    for line in list:
#        stat_list.setdefault(line[0], {"lat" :float(line[1]),"long": float(line[2]), "date" :})
        stat_list.setdefault(line[0], [float(line[1]),float(line[2])])
    print(stat_list)
    return stat_list

station_data = dict_formatting(data)

fig,ax = plt.subplots()
fig.suptitle("Stations")
fig.tight_layout()
ax.xaxis.set_major_locator(ticker.NullLocator())
ax.yaxis.set_major_locator(ticker.NullLocator())

for keys in station_data: ax.plot(station_data[keys][1],station_data[keys][0], marker=".", color="blue")#, ax.annotate(keys, (station_data[keys][1],station_data[keys][0]))
plt.show()

