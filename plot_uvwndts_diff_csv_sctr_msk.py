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

file = open('asct_sort_201503.csv','rU')
for line in file:
    cells = line.split( "\t" )
    dt.append((cells[0]))
    uw.append((cells[1]))
    vw.append((cells[2]))

file.close()

file1 = open('rsct_sort_201503.csv','rU')
for line1 in file1:
    cells1 = line1.split( "\t" )
    dt1.append((cells1[0]))
    uw1.append((cells1[1]))
    vw1.append((cells1[2]))

file1.close()

#print dt1, uw1

uw_x = np.ma.array(uw,dtype=float)
uw1_x = np.ma.array(uw1,dtype=float)
vw_x = np.ma.array(vw,dtype=float)
vw1_x = np.ma.array(vw1,dtype=float)

msk_uw, msk_vw = [],[]
msk_uw1,msk_vw1= [],[]

msk_uw = np.ma.masked_where(abs(uw_x) > 10, uw_x)
msk_uw1 = np.ma.masked_where(abs(uw1_x) > 10, uw1_x) 
msk_vw = np.ma.masked_where(abs(vw_x) > 10, vw_x)
msk_vw1 = np.ma.masked_where(abs(vw1_x) > 10, vw1_x) 

diffu = abs(msk_uw) - abs(msk_uw1)
diffu = abs(msk_vw) - abs(msk_vw1)
print diffu
win_len = 60
ham_u = han_smoother(diffu, window_len=win_len)
ham_v = han_smoother(diffv, window_len=win_len)
dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
#print dt_time

dt_max = max(dt_time)
dt_min = min(dt_time)

line1=plt.plot(dt_time,ham_u,label='ASCAT')
#line2=plt.plot(dt_time,ham_uw1,label='RSCAT')

days = DayLocator(interval=1)
hours = HourLocator(interval=6)
daysFmt = DateFormatter('%d')
plt.gca().xaxis.set_major_locator(days)
plt.gca().xaxis.set_major_formatter(daysFmt)
plt.gca().xaxis.set_minor_locator(hours)
plt.xlabel("Days") 
plt.ylabel("UWind")
plt.legend([line1],["ASCAT-RSCAT"],loc='upper right',prop={'size':8,'weight':'bold'})
 

#plt.locator_params(axis='x', nticks=30) 
plt.show()
