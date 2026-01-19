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

###################Make dates using datetime#######################
print file1

yyyy = file1[52:56]
mm = file1[56:58]
dd = file1[58:60]
hh = file1[61:63]

yyyymmdd = yyyy+mm+dd
yyyymmddhh = yyyy+mm+dd+hh
print yyyy,mm,dd, hh, yyyymmddhh

dates = datetime(int(yyyy),int(mm),int(dd),int(hh))
#dates = dt(int(yyyy),int(mm),int(dd),int(hh))
print dates
dt_tim_290_coloc = [dates+timedelta(hours=hr_290) for hr_290 in tim_290]
real_dt_time_290 = []
real_dt_time_290 = [tim_temp.strftime('%Y%m%d%H%M') for tim_temp in dt_tim_290_coloc]
print real_dt_time_290
sys.exit()
