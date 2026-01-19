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

#file='../2016_m2_mxc/uvclass_m2_rsc_repro.diag_conv_uv_ges.20160130_00z.nc4'
file='../2016/d5124_m2_jan10.diag_conv_uv_ges.20160129_18z.nc4'

ps = nc4.Dataset(file)

#psv is all observations
psv = ps.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 282
psused = {}

for key in psv:
  if (np.ndim(psv[key]) == 1):
    sub = ma.masked_where(psv['Observation_Type'][:] != 282.0, psv[key][:] , copy=True)
    sub = ma.masked_where(psv['Time'][:] >= 1.0, sub, copy=True)
    #sub = ma.masked_where(psv['Analysis_Use_Flag'][:] != 1.0, sub, copy=True)
    psused[key] = sub

lon_282 = psused['Longitude'].compressed()
lat_282 = psused['Latitude'].compressed()
u_282 = psused['u_Observation'].compressed()
v_282 = psused['v_Observation'].compressed()
tim_282 = psused['Time'].compressed()
print len(lon_282), len(lat_282), len(tim_282)
#####################################

file1='../2016/d5124_m2_jan10.diag_conv_uv_ges.20160129_18z.nc4'
#file1='2016_m2_mxc/uvclass_m2_rsc_repro.diag_conv_uv_ges.20160129_18z.nc4'

ps1 = nc4.Dataset(file1)

#psv is all observations
psv1 = ps1.variables

#psused is created from psv, masking out the 2 different observation types: 290 and 282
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
u_290_coloc = []

common_282_all = []
u_282_coloc = []

idx_lat_290 = []
idx_lat_282 = []

idx_lon_290 = []
idx_lon_282 = []

set_290 = set()
set_282 = set()

print len(lat_282)
#for val1 in range(0,len(lat_282)):
for v1, val1 in enumerate(lat_282):
  for i, item in enumerate(lat_290):
    if (abs(item - val1) < 0.1):
      #print item,val1
      idx_lat_290.append(i)
      idx_lat_282.append(v1)

print len(list(idx_lat_290))
print len(list(idx_lat_282))

for idx, val in enumerate(idx_lat_282):  
  for idx2, val2 in enumerate(idx_lat_290):
      if (abs(lon_290[val2] - lon_282[val]) < 1.1 and abs(lat_290[val2] - lat_282[val]) < 0.1):
        #print lat_290[val2], lat_282[val],lon_290[val2],lon_282[val]
        if val2 not in set_290:
          idx_lon_290.append(val2)
          set_290.add(val2)
        if val not in set_282:  
          idx_lon_282.append(val)
          set_282.add(val)


print len(list(idx_lon_290)), (list(idx_lon_290))
print len(list(idx_lon_282)), (list(idx_lon_282))

for val in range(0, len(idx_lon_290)):
  print u_290[idx_lon_290[val]]
  u_290_coloc.append(u_290[idx_lon_290[val]])
for val2 in range(0, len(idx_lon_282)):
  print u_282[idx_lon_282[val2]]
  u_282_coloc.append(u_282[idx_lon_282[val2]])

#for val2 in range(0,len(lon_282)):
#for v2, val2 in enumerate(lon_282):
#  for j, item in enumerate(lon_290):
#    if (abs(item - val2) < 0.1):
#      print item,val2
#      idx_lon_290.append(j)
#      idx_lon_282.append(v2)

#print (list(idx_lon_290))
#print (list(idx_lon_282))
#common_290 = list(set(idx_lat_290) & set(idx_lon_290))
#print common_290

#print len(list(idx_lon_282))
#print len(list(idx_lat_282))
#common_282 = list(set(idx_lat_282) & set(idx_lon_282))
#print common_282

#for val2 in range(0,len(lon_282)):
#for v2, val2 in enumerate(lon_282):
#  for j, jtem in enumerate(lon_290):
#    if (abs(jtem - val2) < 0.1):
      #print j,val2
#      idx_lon_290.append(j)
#      idx_lon_282.append(v2)


#common_290 = list(set(idx_lat_290) & set(idx_lon_290))
#common_282 = list(set(idx_lat_282) & set(idx_lon_282))

#for val in range(0,len(common_290)):
  #print lon_290[val]
  #u_290_coloc.append(lon_290[val]) #extend doesn't work here
#for val in range(0,len(common_282)):
  #print val
  #u_282_coloc.append(lon_282[val])



#rint len(common_290), len(common_282)


#for val1 in range(0,len(lat_282)):
#   print "lat", [i for i, item in enumerate(lat_290) if (abs(item - lat_282[val1]) < 0.1)]
