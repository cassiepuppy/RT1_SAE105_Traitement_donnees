import csv

table=[]
with open('Exemple_cours.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
#        print(','.join(row))
        table.append(row)
#print(table)
#print(table[1][4])


del table[0]
#print(table)



for i in range(len(table)):
    table[i][2]=int(table[i][2])
#print(table)



D=[0,0,0,0]

for i in range(len(table)):
    if table[i][2]<1800:
        D[0]=D[0]+1
    elif table[i][2]<1850:
        D[1]=D[1]+1
    elif table[i][2]<1900:
        D[2]=D[2]+1
    else:
        D[3]=D[3]+1
#print(D)



import matplotlib.pyplot as plt
import numpy as np

y = np.array(D)
mylabels = ['avant 1800', '1800-1850', '1850-1900', 'après 1900']
plt.pie(y, labels=mylabels)
plt.title('Une brève histoire des R&T')
plt.show()


