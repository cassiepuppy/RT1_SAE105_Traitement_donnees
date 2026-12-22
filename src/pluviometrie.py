"""
Authors : cassie
Date : 2026-12-22

Establishing the rainiest area using Meteo-France's data
"""

import csv
import matplotlib.pyplot as plt

### Importing data from csv file

data = []

def import_csv(file_list):
    with open(file_list,newline='') as csvfile:
        reader=csv.reader(csvfile,delimiter=';')
        for row in reader:
            data.append(row)
        
### Defining file source depending on area and time scale

daily_departement = []
