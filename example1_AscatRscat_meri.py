import netCDF4 as nc4
import matplotlib.pyplot as plt
import numpy as np
import numpy.ma as ma
from scipy.spatial import distance
from mpl_toolkits.basemap import Basemap

# to create ncdf4 files need the following tools
import datetime  # Python standard library datetime  module
import time
from netCDF4 import Dataset,num2date, date2num  # http://code.google.com/p/netcdf4-python/
from datetime import datetime, timedelta

file='../MERRA2_CONV/2016_m2_mxc/m2_rsc_repro.diag_conv_uv_ges.20160530_12z+20160530_12z.nc4'
#file='../2016/d5124_m2_jan10.diag_conv_uv_ges.20160228_18z.nc4'

ps = nc4.Dataset(file)

#psv is all observations
psv = ps.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 285
psused = {}

for key in psv:
  if (np.ndim(psv[key]) == 1):
    sub = ma.masked_where(psv['Observation_Type'][:] != 285.0, psv[key][:] , copy=True)
    sub = ma.masked_where(psv['Time'][:] >= 1.0, sub, copy=True)
    #sub = ma.masked_where(psv['Analysis_Use_Flag'][:] != 1.0, sub, copy=True)
    psused[key] = sub

lon_285 = psused['Longitude'].compressed()
lat_285 = psused['Latitude'].compressed()
u_285 = psused['u_Observation'].compressed()
v_285 = psused['v_Observation'].compressed()
tim_285 = psused['Time'].compressed()
print len(lon_285), len(lat_285), len(tim_285)
#####################################

file1='../MERRA2_CONV/2016/d5124_m2_jan10.diag_conv_uv_ges.20160530_12z.nc4'
#file1='2016_m2_mxc/uvclass_m2_rsc_repro.diag_conv_uv_ges.20160129_18z.nc4'

ps1 = nc4.Dataset(file1)

#psv is all observations
psv1 = ps1.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 285
psused1 = {}

for key in psv1:
  if (np.ndim(psv1[key]) == 1):
    sub = ma.masked_where(psv1['Observation_Type'][:] != 290.0, psv1[key][:] , copy=True)
    sub = ma.masked_where(psv1['Time'][:] >= 1.0, sub, copy=True)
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
v_290_coloc = []

common_285_all = []
v_285_coloc = []

idx_lat_290 = []
idx_lat_285 = []

idx_lon_290 = []
idx_lon_285 = []

set_290 = set()
set_285 = set()

print len(lat_285)
#for val1 in range(0,len(lat_285)):
for v1, val1 in enumerate(lat_285):
  for i, item in enumerate(lat_290):
    if (abs(item - val1) < 0.1):
      #print item,val1
      idx_lat_290.append(i)
      idx_lat_285.append(v1)

print len(list(idx_lat_290))
print len(list(idx_lat_285))

for idx, val in enumerate(idx_lat_285):  
  for idx2, val2 in enumerate(idx_lat_290):
      if (abs(lon_290[val2] - lon_285[val]) < 1.1 and abs(lat_290[val2] - lat_285[val]) < 0.1):
        #print lat_290[val2], lat_285[val],lon_290[val2],lon_285[val]
        #if val2 not in set_290:
          idx_lon_290.append(val2)
          #set_290.add(val2)
        #if val not in set_285:  
          idx_lon_285.append(val)
          #set_285.add(val)


#print len(list(idx_lon_290)), (list(idx_lon_290))
#print len(list(idx_lon_285)), (list(idx_lon_285))

for val in range(0, len(idx_lon_290)):
  #print v_290[idx_lon_290[val]]
  v_290_coloc.append(v_290[idx_lon_290[val]])
for val2 in range(0, len(idx_lon_285)):
  #print v_285[idx_lon_285[val2]]
  v_285_coloc.append(v_285[idx_lon_285[val2]])

#plt.scatter(v_290_coloc, v_285_coloc)
#plt.plot(np.unique(v_290_coloc), np.poly1d(np.polyfit(v_290_coloc, v_285_coloc, 1))(np.unique(v_290_coloc)))
plt.scatter(v_290_coloc, v_285_coloc, color = 'blue' )
plt.plot([-10,15], [-10,15], color='black', alpha=0.5, linestyle='--')
plt.axis([-10, 15, -10, 15])

plt.title('Scatter plot 2016053012')
plt.xlabel('Ascat:v_290')
plt.ylabel('Rscat:v_285')
plt.show()
