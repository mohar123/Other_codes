import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

dt,uw,vw = [],[],[]
dt1,uw1,vw1 = [],[],[]

#csv_reader = csv.reader(open('ascat_sort_20150330.csv'), delimiter='\t')
#columns = list(zip(*csv_reader))
#print columns
#col_2 = [x[1] for x in csv_reader]
#print x

file = open('asct_sort_201503.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))

file.close()

file1 = open('rsct_sort_201503.csv','rU')
for line1 in file1:
    cells1 = line1.split( "\t" )
    dt1.append((cells1[0]))
    uw1.append((cells1[1]))

file1.close()

print dt1, uw1
dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
print dt_time

dt_max = max(dt_time)
dt_min = min(dt_time)

plt.plot(dt_time,uw)
plt.plot(dt_time,uw1)
days = DayLocator(interval=1)
hours = HourLocator(interval=6)
daysFmt = DateFormatter('%d')
plt.gca().xaxis.set_major_locator(days)
plt.gca().xaxis.set_major_formatter(daysFmt)
plt.gca().xaxis.set_minor_locator(hours)

#plt.locator_params(axis='x', nticks=30) 
plt.show()
