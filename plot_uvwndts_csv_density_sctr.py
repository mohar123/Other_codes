import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import gaussian_kde

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

dt,uw,vw = [],[],[]
dt1,uw1,vw1 = [],[],[]

file = open('201503/asct_201503.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))
    vw.append((cells[2]))

file.close()

file1 = open('201503/rsct_201503.csv','rU')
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

# Calculate the point density
xy = np.vstack([uw_x,uw1_x])
z = gaussian_kde(xy)(xy)

# Sort the points by density, so that the densest points are plotted last
idx = z.argsort()
uw_x, uw1_x, z = uw_x[idx], uw1_x[idx], z[idx]



dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
#print dt_time

plt.scatter(uw_x, uw1_x, c=z, s=50, edgecolor='')
plt.plot([-20,20], [-20,20], color='black', linestyle='--')
plt.plot(np.unique(uw_x),np.poly1d(np.polyfit(uw_x,uw1_x,1))(np.unique(uw_x)), color='black',linewidth=1.0 )
plt.axis([-20,20,-20,20])
plt.colorbar()


plt.title('UWind Scatter plot May 2015')
plt.xlabel('Ascat:u_290')
plt.ylabel('Rscat:u_285')
 

#plt.locator_params(axis='x', nticks=30) 
plt.show()
