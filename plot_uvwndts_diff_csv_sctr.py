import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime
#############################################
def han_smoother(inx,window_len=30):
    x = np.ma.masked_invalid(inx)
    
    msk = np.ma.getmask(x)

    s = x * 0.0
    sz = s.size
    w=np.hanning(window_len)

    for i in np.arange(sz):
        st = max([0,i-window_len/2])
        stcor=(window_len/2)-min([window_len/2,i])+1
        en = min([sz-1, st+window_len-stcor])
        wst=stcor-1
        wen=min([window_len/2,sz-i])+(window_len/2 - 1)
        #print(st,en,wst,wen)
        #print(st,en,en-st)
        if (np.isfinite(inx[i])):
            crms = x[st:en]
            cmsk = np.ma.getmask(crms)
            cwin = w[wst:wen]
            #print(cmsk,crms,cwin)

            cwin = np.ma.array(cwin,mask=cmsk)
            
            cwin = cwin/cwin.sum()
            for cw,rs in zip(cwin,crms):
                if (np.isfinite(rs)):
                    s[i] = s[i] + cw*rs
        else:
            s[i] = float('NaN')
            
    return s
########################################
dt,uw,vw = [],[],[]
dt1,uw1,vw1 = [],[],[]
diffu, diffv = [],[]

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

diffu = uw_x - uw1_x
diffv = vw_x - vw1_x
print dt

#indices = np.argsort([[dt],[diffu],[diffv]])
indices = np.argsort(dt)
print indices
sort_diffu = diffu[indices]
sort_diffv = diffv[indices]
#sort_diffu = np.array([sort_diffu[i] for i in sorted(indices)])

win_len = 30
ham_u = han_smoother(sort_diffu, window_len=win_len)
ham_v = han_smoother(sort_diffv, window_len=win_len)
dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
#print dt_time


dt_max = max(dt_time)
dt_min = min(dt_time)

line1=plt.plot(np.array(sorted(dt_time)),ham_u,label='ASCAT')
#line2=plt.plot(np.array(sorted(dt_time)),ham_v,label='RSCAT')

days = DayLocator(interval=1)
hours = HourLocator(interval=6)
daysFmt = DateFormatter('%d')
plt.gca().xaxis.set_major_locator(days)
plt.gca().xaxis.set_major_formatter(daysFmt)
plt.gca().xaxis.set_minor_locator(hours)
plt.xlabel("Days") 
plt.ylabel("UWind")
plt.legend([line1],["ASCAT-RSCAT:UWind"],loc='upper right',prop={'size':8,'weight':'bold'})
 

#plt.locator_params(axis='x', nticks=30) 
plt.show()
