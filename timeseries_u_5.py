import matplotlib.pyplot as plt
from matplotlib.dates import DayLocator, HourLocator, DateFormatter, drange
from numpy import arange
from datetime import datetime
import numpy as np
import numpy.ma as ma
from mpl_toolkits.basemap import Basemap
from netCDF4 import Dataset,netcdftime,num2date
import colormaps
import sys
import csv

dt,uw,vw,uw_rms,vw_rms = [],[],[],[],[]
dt1,uw1,vw1,uw1_rms,vw1_rms = [],[],[],[],[]
file = open('asct_monmean.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))
    vw.append((cells[2]))
    uw_rms.append((cells[3]))
    vw_rms.append((cells[4]))

file.close()

file1 = open('rsct_monmean.csv','rU')
for line1 in file1:
    cells1 = line1.split( "\t" )
    dt1.append((cells1[0]))
    uw1.append((cells1[1]))
    vw1.append((cells1[2]))
    uw1_rms.append((cells1[3]))
    vw1_rms.append((cells1[4]))
file1.close()

print dt1, uw_rms
dt_time = [datetime.strptime(tim_temp,'%Y%m') for tim_temp in dt]
print dt_time

#################################

fig,(ax1, ax2)= plt.subplots(2, sharex=True, sharey=True, figsize=(8,6))
#ax_ = ax2.twinx()

line1,=ax1.plot(dt_time,uw, label='Line 1',alpha=0.5)
line2,=ax1.plot(dt_time,uw_rms, label='Line 2',color='r',alpha=0.5)
line3,=ax1.plot(dt_time,uw1, label='Line 3',color='blue',linestyle='--')
line4,=ax1.plot(dt_time,uw1_rms, label='Line 4',color='r',linestyle='--')

ax1.xaxis.set_visible(False)
ax1.legend([line1,line2,line3,line4],['U_ASCT_bias','U_ASCT_rmse','U_RSCT_bias','U_RSCT_rmse'], loc='center right', prop={'size':8,'weight':'bold'})

line1,=ax2.plot(dt_time,vw, label='Line 1',alpha=0.5)
line2,=ax2.plot(dt_time,vw_rms, label='Line 2',color='r',alpha=0.5)
line3,=ax2.plot(dt_time,vw1, label='Line 3',color='blue',linestyle='--')
line4,=ax2.plot(dt_time,vw1_rms, label='Line 4',color='r',linestyle='--')

#plt.setp([a.get_xticklabels() for a in fig.axes[:-1]],rotation='vertical')
plt.xticks(rotation=90,size=8)
ax2.legend([line1,line2,line3,line4],['V_ASCT_bias','V_ASCT_rmse','V_RSCT_bias','V_RSCT_rmse'], loc='center right', prop={'size':8,'weight':'bold'})
#fig.autofmt_xdate()
plt.xlabel("Time")
ax1.set_ylabel('Zonal Wind (m$\mathregular{s^{-1}})$')
ax1.set_yticks([-1,-0.5,0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5, 5.5,6,6.5,7,7.5])
ax2.set_ylabel("Meridional Wind (m$\mathregular{s^{-1}}$)")
ax2.set_yticks([-1,-0.5,0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5, 5.5,6,6.5,7,7.5])
ax1.set_title('Monthly Mean Time-Series')
#plt.legend([line1],['SubType=285'], loc=2,prop={'size':10})
fig.subplots_adjust(hspace=0)
#plt.setp([a.get_xticklabels() for a in fig.axes[:-1]], visible=False)
figname = 'uvwind_monmean_ts.png'
plt.savefig(figname,bbox_inches='tight')
plt.close(fig)
#################################
