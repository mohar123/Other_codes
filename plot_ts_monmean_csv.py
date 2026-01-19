import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

dt,uw,vw,uw_rms,vw_rms, = [],[],[],[],[]
dt1,uw1,vw1,uw1_rms,vw1_rms = [],[],[],[],[]
del_uw_uw1,del_vw_vw1=[],[]
del_uw_uw1_rms,del_vw_vw1_rms=[],[]

#csv_reader = csv.reader(open('ascat_sort_20150330.csv'), delimiter='\t')
#columns = list(zip(*csv_reader))
#print columns
#col_2 = [x[1] for x in csv_reader]
#print x

file = open('asct_monmean.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append(float(cells[1]))
    vw.append(float(cells[2]))
    uw_rms.append(float(cells[3]))
    vw_rms.append(float(cells[4]))
file.close()

file1 = open('rsct_monmean.csv','rU')
for line1 in file1:
    cells1 = line1.split( "\t" )
    dt1.append((cells1[0]))
    uw1.append(float(cells1[1]))
    vw1.append(float(cells1[2]))
    uw1_rms.append(float(cells1[3]))
    vw1_rms.append(float(cells1[4]))
file1.close()

del_uw_uw1=list(np.array(uw) - np.array(uw1))
del_vw_vw1=list(np.array(vw) - np.array(vw1))

del_uw_uw1_rms=list(np.array(uw_rms) - np.array(uw1_rms))
del_vw_vw1_rms=list(np.array(vw_rms) - np.array(vw1_rms))

dt_time = [datetime.strptime(tim_temp,'%Y%m') for tim_temp in dt]

ax = plt.subplot(1,1,1)

p1,= plt.plot(dt_time,del_uw_uw1_rms)
p2,= plt.plot(dt_time,del_vw_vw1_rms)
p3,= plt.plot([datetime(2014, 10,1),datetime(2016, 8,1)],[0,0],color='black', alpha=0.5, linestyle='--')
plt.xticks(rotation=90,size=8)
plt.legend([p1,p2],['U_ASCT_RSCT_RMS','V_ASCT_RSCT_RMS'],loc='upper right', prop={'size':8})
#days = DayLocator(interval=1)
#hours = HourLocator(interval=6)
#daysFmt = DateFormatter('%d')
#plt.gca().xaxis.set_major_locator(days)
#plt.gca().xaxis.set_major_formatter(daysFmt)
#plt.gca().xaxis.set_minor_locator(hours)

#plt.locator_params(axis='x', nticks=30) 
plt.show()
