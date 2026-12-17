import csv
import matplotlib.pyplot as plt

file_list = ['data/filt_2008.csv','data/filt_2016.csv','data/filt_2021.csv','data/filt_2023.csv']

table_list = [[],[],[],[]] # list of lists, one list for each year

for i in range(len(file_list)):
    with open(file_list[i],newline='') as csvfile:
        reader=csv.reader(csvfile,delimiter=',')
        for row in reader:
            table_list[i].append(row) # append the line to the appropriate list


def filtering_func(table) -> list:
    filter_list = []
    for line in table:
        if line[0] == '89': # Selection des communes dans l'Yonne
            filter_list.append((line[1], line[2])) # On ajoute les champs du nom de la ville et sa pop. totale
    return filter_list

def sum_pop(table) -> int:
    tot=0
    for line in table:
        tot += int(line[1])
    return tot

filtered = []
for tab in table_list:
    filtered.append(filtering_func(tab))

sum1 = sum_pop(filtered[0])
sum2 = sum_pop(filtered[1])
sum3 = sum_pop(filtered[2])
sum4 = sum_pop(filtered[3])

years = [2008, 2016, 2021, 2023]
values_tot = [sum1, sum2, sum3, sum4]

print(values_tot)

fig, ax = plt.subplots()
ax.plot(years, values_tot, label="Évolution de la population totale de l'Yonne entre 2008 et 2023")
ax.set_ylim(ymin=0, ymax= 500000)
plt.show()



#sorted_by_year = sorted(bands,key=lambda bands: bands[2]) # sorting thingy
