import netCDF4 as nc4
import matplotlib.pyplot as plt
import numpy as np
import numpy.ma as ma
import colormaps
from numpy import *
from scipy.stats import mode
import scipy.stats as stats
from scipy.interpolate import griddata
import cartopy
#from cartopy.mpl.ticker import LongitudeFormatter, LatitudeFormatter
from cartopy.mpl.gridliner import LONGITUDE_FORMATTER, LATITUDE_FORMATTER
import cartopy.crs       as     ccrs
import cartopy.feature   as     cfeature
import cartopy.io.shapereader as shapereader
import cartopy.util
import matplotlib.ticker as mticker
import gmao_tools as gt
import ncdiag as ncd
import xarray as xr
import sys

ds1 = xr.open_dataset('pert_sub_ensstd_omf_ctlskt_ctl_airsaqua_ch168_200508.nc', engine='netcdf4')
print(ds1.keys())

ds2 = xr.open_dataset('pert_sub_ensstd_omf_avhrr_ctl_airsaqua_ch168_200508.nc', engine='netcdf4')
print(ds2.keys())

ds3 = xr.open_dataset('ensmean_abs_omf_avhrr_ctlskt_airsaqua_200508_18.nc', engine='netcdf4')
print(ds3.keys())

map_projection = ccrs.PlateCarree()
data_transform = ccrs.PlateCarree()
from cartopy.util import add_cyclic_point

fig = plt.figure(tight_layout=False)

##Plot1 ##
ax1 = fig.add_subplot(2,1,1, projection=map_projection)
lats1= ds1['lat'].values
lons1= ds1['lon'].values
data1= ds1.temp
print(data1.shape)
data1.loc[0,:] = data1.loc[2,:]
data1.loc[358,:] = data1.loc[356,:]

data1, lons1 = cartopy.util.add_cyclic_point(data1.T, coord=lons1)
print(data1.shape)
#print(data[:,360])
lon1 = ds1.coords['lon']

levs = np.arange(-8.,8.5,0.5)
#levels = [-0.6,-0.4,-0.2,-0.1,-0,0.1,0.2,0.4,0.60,.7]
#plt.contourf(lons,lats,data,levs,cmap='seismic',transform=ccrs.PlateCarree())
p1=plt.contourf(lons1,lats1,data1,levs,cmap='seismic',transform=ccrs.PlateCarree())
#p1=plt.contourf(lons1,lats1,data1*0.1,cmap='seismic',transform=ccrs.PlateCarree())
#plt.plot(90.0, 0.0,'k*',markersize= '12')
ax1.set_extent([-180, 180, -60, 60], ccrs.PlateCarree())
ax1.add_feature(cfeature.LAND, zorder=100, edgecolor='k')
ax1.set_title('(a) EXP_SKT and CTL',fontsize=10)
#ax.legend(fontsize='small')
gl = ax1.gridlines(crs=ccrs.PlateCarree(), draw_labels=True,linewidth=2, color='gray', alpha=0.5, linestyle='--')
gl.xlabels_top = False
gl.xlabels_bottom = False
gl.ylabels_right = False
gl.xlines = False
#gl.xlocator = mticker.FixedLocator([-180,-120,-60,0,60,120,180])
gl.ylocator = mticker.FixedLocator([-60,-30,0,30,60])
gl.xformatter = LONGITUDE_FORMATTER
gl.yformatter = LATITUDE_FORMATTER
ax1.coastlines()
plt.colorbar(p1,fraction=0.046, pad=0.04)

##Plot 2##
ax2 = fig.add_subplot(2,1,2, projection=map_projection)
lats2= ds2['lat'].values
lons2= ds2['lon'].values
data2= ds2.temp
print(data2.shape)
data2.loc[0,:] = data2.loc[2,:]
data2.loc[358,:] = data2.loc[356,:]

data2, lons2 = cartopy.util.add_cyclic_point(data2.T, coord=lons2)
print(data2.shape)
#print(data[:,360])
lon2 = ds2.coords['lon']

levs = np.arange(-8.,8.5, 0.5)
p2=plt.contourf(lons2,lats2,data2,levs,cmap='seismic',transform=ccrs.PlateCarree())
#p2=plt.contourf(lons2,lats2,data2*0.1,cmap='seismic',transform=ccrs.PlateCarree())
ax2.set_extent([-180, 180, -60, 60], ccrs.PlateCarree())
ax2.add_feature(cfeature.LAND, zorder=100, edgecolor='k')
ax2.set_title('(b) EXP_AVHRR and CTL',fontsize=10)
#ax.legend(fontsize='small')
gl = ax2.gridlines(crs=ccrs.PlateCarree(), draw_labels=True,linewidth=2, color='gray', alpha=0.5, linestyle='--')
gl.xlabels_top = False
gl.xlabels_bottom = False
gl.ylabels_right = False
gl.xlines = False
#gl.xlocator = mticker.FixedLocator([-180,-120,-60,0,60,120,180])
gl.ylocator = mticker.FixedLocator([-60,-30,0,30,60])
gl.xformatter = LONGITUDE_FORMATTER
gl.yformatter = LATITUDE_FORMATTER
ax2.coastlines()

#fig.subplots_adjust(right=0.95)
#cbar_ax = fig.add_axes([0.85, 0.15, 0.05, 0.70])
#fig.colorbar(p,cax=cbar_ax)
plt.colorbar(p2,fraction=0.046, pad=0.04)
#plt.savefig('ensstd_omb_avhrr_ctlskt_ctl_airs123.png')
plt.show()
sys.exit()
