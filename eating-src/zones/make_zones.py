#!/usr/bin/env python3
"""World plant hardiness zones, worked out the way the USDA map is.

    python3 make_zones.py tnn.nc

tnn.nc is the World Bank Climate Change Knowledge Portal's ERA5 layer "tnn" (the coldest night of each year),
averaged over 1991-2020: data/era5-x0.25/tnn/era5-x0.25-historical/
climatology-tnn-annual-mean_era5-x0.25_era5-x0.25-historical_climatology_mean_1991-2020.nc
in the public bucket wbg-cckp.s3.amazonaws.com. Each 0.25-degree cell's average coldest night is put into the
USDA's 10 F zones and 5 F half zones (zone 1 starts at -60 F). Sea cells are blanked with the global-land-mask
package. Writes zones.png next to this script: an 8-bit grey image, 1440 x 720, plain latitude/longitude, where
a pixel's value is the half zone (1 = 1a, 2 = 1b, ... 26 = 13b) and 0 is sea or no data. The page draws its map
layers from this image."""
import sys, os, numpy as np, netCDF4
from PIL import Image
from global_land_mask import globe
d = netCDF4.Dataset(sys.argv[1])
var = [v for v in d.variables if v.startswith("climatology-tnn")][0]
t = np.array(d.variables[var][0], dtype=float)            # degC, lat x lon
lat = np.array(d.variables["lat"][:]); lon = np.array(d.variables["lon"][:])
if lat[0] < lat[-1]:
    t, lat = t[::-1], lat[::-1]
lon = np.where(lon > 180, lon - 360, lon); o = np.argsort(lon); t, lon = t[:, o], lon[o]
t = t[:720]; lat = lat[:720]                                # 721 rows -> 720 (drop the south pole row)
F = t * 9 / 5 + 32
half = np.floor((F + 60) / 5).astype(int) + 1               # 1 = 1a (-60 to -55 F)
half = np.clip(half, 1, 26)
LON, LAT = np.meshgrid(lon, lat)
land = globe.is_land(np.clip(LAT, -89.99, 89.99), LON)
half[~land | np.isnan(F)] = 0
Image.fromarray(half.astype(np.uint8), "L").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zones.png"), optimize=True)
z = half[half > 0]
print("land cells", z.size, "zones", np.bincount((z + 1) // 2)[1:])
