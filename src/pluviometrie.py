"""
Authors : cassie
Date : 2026-12-22

Establishing the rainiest area using Meteo-France's data
"""

import csv
import matplotlib.pyplot as plt

### Importing data from csv file

data = []
file_list = ["../data/processed_Q_21_previous-1950-2024_RR-T-Vent.csv"]

def import_csv(file_list):
    for file in file_list:
        with open(file,newline='') as csvfile:
            reader=csv.reader(csvfile,delimiter=';')
            for row in reader:
                data.append(row)
        
### Defining file source depending on area and time scale

daily_departement = []
