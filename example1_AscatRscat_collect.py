import netCDF4 as nc4
import matplotlib.pyplot as plt
import numpy as np
import numpy.ma as ma
from scipy.spatial import distance
from mpl_toolkits.basemap import Basemap
import sys
import csv

# to create ncdf4 files need the following tools
import datetime  # Python standard library datetime  module
import time
from netCDF4 import Dataset,num2date, date2num  # http://code.google.com/p/netcdf4-python/
from datetime import datetime, timedelta

file='../MERRA2_CONV/2015_m2_mxc/m2_rsc_repro.diag_conv_uv_ges.20150330_18z+20150330_18z.nc4'
#file='../2016/d5124_m2_jan10.diag_conv_uv_ges.20160228_18z.nc4'

ps = nc4.Dataset(file)

#psv is all observations
psv = ps.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 285
psused = {}

for key in psv:
  if (np.ndim(psv[key]) == 1):
    sub = ma.masked_where(psv['Observation_Type'][:] != 285.0, psv[key][:] , copy=True)
    #sub = ma.masked_where(psv['Time'][:] >= 1.0, sub, copy=True)
    #sub = ma.masked_where(psv['Analysis_Use_Flag'][:] != 1.0, sub, copy=True)
    psused[key] = sub

lon_285 = psused['Longitude'].compressed()
lat_285 = psused['Latitude'].compressed()
u_285 = psused['u_Observation'].compressed()
v_285 = psused['v_Observation'].compressed()
tim_285 = psused['Time'].compressed()
print len(lon_285), len(lat_285), len(tim_285)
#####################################

file1='../MERRA2_CONV/2015/d5124_m2_jan10.diag_conv_uv_ges.20150330_18z.nc4'
#file1='2016_m2_mxc/uvclass_m2_rsc_repro.diag_conv_uv_ges.20160129_18z.nc4'

ps1 = nc4.Dataset(file1)

#psv is all observations
psv1 = ps1.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 285
psused1 = {}

for key in psv1:
  if (np.ndim(psv1[key]) == 1):
    sub = ma.masked_where(psv1['Observation_Type'][:] != 290.0, psv1[key][:] , copy=True)
    #sub = ma.masked_where(psv1['Time'][:] >= 1.0, sub, copy=True)
    #sub = ma.masked_where(psv1['Analysis_Use_Flag'][:] != 1.0, sub, copy=True)
    psused1[key] = sub


lon_290=psused1['Longitude'].compressed()
lat_290=psused1['Latitude'].compressed()
u_290=psused1['u_Observation'].compressed()
v_290=psused1['v_Observation'].compressed()
tim_290=psused1['Time'].compressed()
print len(lon_290), len(lat_290), len(tim_290)
##########################################

common_290_all = []
u_290_coloc = []
v_290_coloc = []
lat_290_coloc = []
lon_290_coloc = []
tim_290_coloc = []

common_285_all = []
u_285_coloc = []
v_285_coloc = []
lat_285_coloc = []
lon_285_coloc = []
tim_285_coloc = []

idx_lat_290 = []
idx_lat_285 = []

idx_lon_290 = []
idx_lon_285 = []
list_idx_lon_290 = []
list_idx_lon_285 = []

set_290 = set()
set_285 = set()

print len(lat_285)
#for val1 in range(0,len(lat_285)):
for v1, val1 in enumerate(lat_285):
  for i, item in enumerate(lat_290):
    if (abs(item - val1) < 0.001):
      #print item,val1
      idx_lat_290.append(i)
      idx_lat_285.append(v1)

print len(idx_lat_290)
print len(idx_lat_285)

#import sys
#sys.exit()

for idx, val in enumerate(idx_lat_285):  
  for idx2, val2 in enumerate(idx_lat_290):
    if (abs(lon_290[val2] - lon_285[val]) < 0.1 and abs(lat_290[val2] - lat_285[val]) < 0.001 and abs(tim_290[val2] - tim_285[val] < 1.0)):
    #if (abs(lon_290[val2] - lon_285[val]) < 0.1 and abs(lat_290[val2] - lat_285[val]) < 0.001):
        #print lat_290[val2], lat_285[val],lon_290[val2],lon_285[val]
          idx_lon_290.append(val2)  
          idx_lon_285.append(val)

print set(idx_lon_290)
print set(idx_lon_285)

list_idx_lon_290[:] = [item for item in idx_lon_290 if item not in set_290 and not set_290.add(item)]
print list_idx_lon_290
list_idx_lon_285[:] = [item for item in idx_lon_285 if item not in set_285 and not set_285.add(item)]
print list_idx_lon_285

for val in range(0, len(list_idx_lon_290)):
  #print u_290[idx_lon_290[val]]
  u_290_coloc.append(u_290[list_idx_lon_290[val]])
  v_290_coloc.append(v_290[list_idx_lon_290[val]])
  lat_290_coloc.append(lat_290[list_idx_lon_290[val]])
  lon_290_coloc.append(lon_290[list_idx_lon_290[val]])
  tim_290_coloc.append(tim_290[list_idx_lon_290[val]])

common_290_all = zip(u_290_coloc,v_290_coloc,lat_290_coloc,lon_290_coloc,tim_290_coloc)

with open('asct_2015033018.csv', 'w') as f:
  writer = csv.writer(f, delimiter='\t')
  for items_290 in common_290_all:
    writer.writerow(items_290)
  
for val2 in range(0, len(list_idx_lon_285)):
  #print u_285[idx_lon_285[val2]]
  u_285_coloc.append(u_285[list_idx_lon_285[val2]])
  v_285_coloc.append(v_285[list_idx_lon_285[val2]])
  lon_285_coloc.append(lon_285[list_idx_lon_285[val2]])
  lat_285_coloc.append(lat_285[list_idx_lon_285[val2]])
  tim_285_coloc.append(tim_285[list_idx_lon_285[val2]])

print tim_285_coloc
print tim_290_coloc 
common_285_all = zip(u_285_coloc,v_285_coloc,lat_285_coloc,lon_285_coloc,tim_285_coloc)

with open('rsct_2015033018.csv', 'w') as f:
    writer = csv.writer(f, delimiter='\t')
    for items_285 in common_285_all:
      writer.writerow(items_285)

#plt.scatter(u_290_coloc, u_285_coloc, color = 'blue' , alpha=0.5)
#plt.plot([-10,15], [-10,15], color='black', alpha=0.5, linestyle='--')
#plt.axis([-10, 15, -10, 15])

#plt.title('Scatter plot 2015052900')
#plt.xlabel('Ascat:u_290')
#plt.ylabel('Rscat:u_285')
#plt.show()
