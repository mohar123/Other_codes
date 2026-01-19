import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LogNorm
from pylab import *


from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

dt,uw,vw = [],[],[]
dt1,uw1,vw1 = [],[],[]

#csv_reader = csv.reader(open('ascat_sort_20150330.csv'), delimiter='\t')
#columns = list(zip(*csv_reader))
#print columns
#col_2 = [x[1] for x in csv_reader]
#print x

file = open('asct_201503.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))
    vw.append((cells[2]))

file.close()

file1 = open('rsct_201503.csv','rU')
for line1 in file1:
    cells1 = line1.split( "\t" )
    dt1.append((cells1[0]))
    uw1.append((cells1[1]))
    vw1.append((cells1[2]))

file1.close()

#print dt1, uw1

uw_x = np.array(uw,dtype=float)
uw1_x = np.array(uw1,dtype=float)
vw_x = np.array(vw,dtype=float)
vw1_x = np.array(vw1,dtype=float)

#ham_uw = smooth(uw_x,90)
#ham_uw1 = smooth(uw1_x,90)

#win_len = 60
#ham_uw = han_smoother(uw_x, window_len=win_len)
#ham_uw1 = han_smoother(uw1_x, window_len=win_len)

dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
#print dt_time

plt.scatter(uw_x, uw1_x, color = 'blue',alpha=0.5 )
#plt.hist2d(uw_x, uw1_x, bins=40, norm=LogNorm())
plt.plot([-20,25], [-20,25], color='black', alpha=0.5, linestyle='--')
plt.axis([-20,25,-20,25])

plt.title('VWind Scatter plot May 2015')
plt.xlabel('Ascat:u_290')
plt.ylabel('Rscat:u_285')
 

#plt.locator_params(axis='x', nticks=30) 
plt.show()
