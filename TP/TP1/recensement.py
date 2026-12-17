import csv

file_list = ['donnees_2008.csv','donnees_2016.csv','donnees_2021.csv','donnees_2023.csv']

table_2008 = []
table_list = []


with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        table_2008.append(row)


filter_list = []


for line in table_2008:
    if line[0] == '89': # sélection du
        filter_list.append((line[1], line[2])) # On ajoute les champs du nom de la ville et sa pop. totale

def filtering_list(table) -> list:
    if line[0]

def sum_pop(table) -> int:
    for line in table:
        tot += line[1]
    return tot


#sorted_by_year = sorted(bands,key=lambda bands: bands[2]) # sorting thingy
