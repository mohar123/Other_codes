import csv
import datetime
import matplotlib.pyplot as plt
import numpy as np

from matplotlib.dates import HourLocator, DayLocator, DateFormatter

from datetime import datetime

###############################define ham smoother
#def smooth(y, box_pts):
#    box = np.ones(box_pts)/box_pts
#    y_smooth = np.convolve(y, box, mode='same')
#    return y_smooth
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

uw_x = np.array(uw,dtype=float)
uw1_x = np.array(uw1,dtype=float)

#ham_uw = smooth(uw_x,90)
#ham_uw1 = smooth(uw1_x,90)

win_len = 60
ham_uw = han_smoother(uw_x, window_len=win_len)
ham_uw1 = han_smoother(uw1_x, window_len=win_len)

dt_time = [datetime.strptime(tim_temp,'%Y%m%d%H%M') for tim_temp in dt]
print dt_time

dt_max = max(dt_time)
dt_min = min(dt_time)

line1=plt.plot(dt_time,ham_uw,label='ASCAT')
line2=plt.plot(dt_time,ham_uw1,label='RSCAT')

days = DayLocator(interval=1)
hours = HourLocator(interval=6)
daysFmt = DateFormatter('%d')
plt.gca().xaxis.set_major_locator(days)
plt.gca().xaxis.set_major_formatter(daysFmt)
plt.gca().xaxis.set_minor_locator(hours)
plt.xlabel("Days") 
plt.ylabel("UWind")
plt.legend([line1,line2],["ASCAT","RSCAT"],loc='upper right',prop={'size':8,'weight':'bold'}) 

#plt.locator_params(axis='x', nticks=30) 
plt.show()
