import csv

file_list = ['filt_2008.csv','filt_2016.csv','filt_2021.csv','filt_2023.csv']

table = []
table_list = []

for file in range(len(file_list)):
    with open(file,newline='') as csvfile:
        reader=csv.reader(csvfile,delimiter=',')
        for row in reader:
            table_list.append(row)


def filtering_list(table) -> list:
    filter_list = []
    for line in table:
        if line[0] == 89:
            filter_list.append((line[1], line[2])) # On ajoute les champs du nom de la ville et sa pop. totale
    return filter_list

def sum_pop(table) -> int:
    for line in table:
        tot += line[1]
    return tot

print(table_list)


#sorted_by_year = sorted(bands,key=lambda bands: bands[2]) # sorting thingy
