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
from cartopy.mpl.ticker import LongitudeFormatter, LatitudeFormatter
import cartopy.crs       as     ccrs
import cartopy.feature   as     cfeature
import cartopy.io.shapereader as shapereader
import cartopy.util
import gmao_tools as gt
import ncdiag as ncd
import xarray as xr
import sys
from mpl_toolkits.basemap import Basemap
import matplotlib.mlab as mlab
import matplotlib.pyplot as plt
import datetime

######################################
########Function####################

###
ds2=xr.open_dataset("remap_slp_reana_360_ctl_mon_200508.nc")

for cdate in gt.get_ndate_timeseries(2005080100,2005083118,hr_inc=6):
    try:
        cdate_c = "{}".format(cdate)
        times = (datetime.datetime.strptime(cdate_c,"%Y%m%d%H"))
        ro = ncd.obs_template('../reana_360_ctlnew/obs_data/reana_360_ctlskt.diag_airs_aqua_ges.$yyyy$mm${dd}_${hh}z.nc4',startdate=cdate,enddate=cdate)

        obs = ro.v('Observation')
        used = ro.v('QC_Flag')
        chn = ro.v('Channel_Index')
        omf = ro.v('Obs_Minus_Forecast_adjusted')
        lat = ro.v('Latitude')
        lon = ro.v('Longitude')

        msk_kx = ((used==0)&(chn==168))
        ro.set_mask(msk_kx)
        ro.use_mask(True)
        omf_msk = omf[msk_kx]
        lat_msk = lat[msk_kx]
        lon_msk = lon[msk_kx]

        #print(len(omf_msk), len(lat_msk), len(lon_msk))

        x_range = np.arange(-180,180,2) #setting grid spacing for x and y
        y_range = np.arange(-90,90,2)

        xbins, ybins = len(x_range), len(y_range)
        print(len(x_range), len(y_range))
        omf_grid, xedges, yedges, binnumber = stats.binned_statistic_2d(lon_msk, lat_msk, values=omf_msk, statistic='mean', bins=[xbins,ybins])
        omf_grid = np.ma.masked_invalid(omf_grid)
        print(len(xedges), len(yedges), omf_grid.shape)
        

        # Allocate the values in lat lon grids (xedeges and yedges are one dimension larger than the omf_grid shape 
        xr_data_1 = xr.DataArray(omf_grid[:],name="temp",coords=[xedges[:-1],yedges[:-1]],dims=['lon', 'lat'])

        #Interpolate the xr_data_1 to 2degreex2degree grid
        xr_data=xr_data_1.interp_like(ds2.SLP)
        
        print(xr_data)


        #define the attributes
        xr_data.lon.attrs["long_name"] = "longitude"
        xr_data.lon.attrs["units"] = "degrees_east"
        xr_data.lon.attrs

        xr_data.lat.attrs["long_name"] = "latitude"
        xr_data.lat.attrs["units"] = "degrees_north"
        xr_data.lat.attrs

        #xr_data.temp.attrs['short_name'] = 'Omf_Grid'
        #xr_data.temp.attrs['long_name'] = 'Omf_Grid'
        #xr_data.temp.attrs['units'] = 'K'

        print(xr_data.lon.shape, xr_data.lat.shape, xr_data.shape)

        nc_filename = ("omf_ctlskt_airsaqua_ch168_%s.nc")%str(cdate_c)
        xr_data.to_netcdf(nc_filename)
    except IOError:
        pass



sys.exit()
######
