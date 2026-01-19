import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np
import sys

days = sys.argv[1]

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

dt,uw,vw = [],[],[]
dt1,uw1,vw1 = [],[],[]

file = open('%s/asct_%s.csv'%(days,days),'rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))
    vw.append((cells[2]))

file.close()

file1 = open('%s/rsct_%s.csv'%(days,days),'rU')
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
mean_uw_asct = np.mean(uw_x)
mean_uw_rsct = np.mean(uw1_x)
mean_vw_asct = np.mean(vw_x)
mean_vw_rsct = np.mean(vw1_x)

rms_uw_asct = np.sqrt(np.mean(np.square(uw_x - mean_uw_asct)))
rms_uw_rsct = np.sqrt(np.mean(np.square(uw1_x - mean_uw_rsct)))
rms_vw_asct = np.sqrt(np.mean(np.square(vw_x - mean_vw_asct)))
rms_vw_rsct = np.sqrt(np.mean(np.square(vw1_x - mean_vw_rsct)))


print mean_uw_asct,mean_uw_rsct,mean_vw_asct,mean_vw_rsct
print rms_uw_asct, rms_uw_rsct, rms_vw_asct, rms_vw_rsct
print days

with open('asct_monmean.csv','a') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerow([days,mean_uw_asct,mean_vw_asct,rms_uw_asct,rms_vw_asct]) 

with open('rsct_monmean.csv','a') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerow([days,mean_uw_rsct,mean_vw_rsct,rms_uw_rsct,rms_vw_rsct])    
    #writer.writerows(list(zip(days,mean_uw_rsct,mean_vw_rsct,rms_uw_rsct,rms_vw_rsct)))

