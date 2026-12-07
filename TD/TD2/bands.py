import csv

bands=[]

with open('file_bands.csv', newline='') as csvfile:
    reader=csv.reader(csvfile, delimiter=',')
    for row in reader:
        bands.append(row)


bands[3].pop # 2a

bands.append(['Monarch of Monsters', 'Vylet Pony', 2024, 00, 93]) #2b
bands.append(['Horse Friends', 'Vylet Pony', 2014, 00, 69]) #2b
bands.append(['CUTIEMARKS (And the Things That Bind Us', 'Vylet Pony', 2021, 00, 74])

len_tot = 0
for i in range(1, len(bands)-1):
    len_tot += int(bands[i][4])
    print(len_tot)
avg_len=format(len_tot/len(bands), )

print(avg_len)
