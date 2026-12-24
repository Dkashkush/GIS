"""Make elevation.tif: the height of the ground around Shimla and Solan, every 30 metres.

You do not need to run this. It shows where elevation.tif came from.
"""

import numpy as np
import rasterio
from rasterio.merge import merge
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject

SITE = "https://copernicus-dem-30m.s3.amazonaws.com"
PIXEL = 30  # metres
WEST, NORTH = 679_980, 3_450_000  # top left corner, in UTM zone 43N
ROWS, COLUMNS = 1_390, 1_170

# The area sits where four 1-degree tiles meet
tiles = []
for latitude in [30, 31]:
    for longitude in [76, 77]:
        name = f"Copernicus_DSM_COG_10_N{latitude}_00_E0{longitude}_00_DEM"
        tiles.append(f"{SITE}/{name}/{name}.tif")

# Pixel edges sit half a pixel away from whole degrees. Matching them avoids shifting the heights.
half = 0.5 / 3600
bounds = (76.86 - half, 30.76 + half, 77.28 - half, 31.20 + half)
heights, transform = merge(tiles, bounds=bounds)

# Change from degrees to UTM, the same coordinates as the landslides
elevation = np.full((ROWS, COLUMNS), np.nan, dtype="float32")
utm = from_origin(WEST, NORTH, PIXEL, PIXEL)
reproject(
    heights[0],
    elevation,
    src_transform=transform,
    src_crs="EPSG:4326",
    dst_transform=utm,
    dst_crs="EPSG:32643",
    dst_nodata=np.nan,
    resampling=Resampling.bilinear,
)

with rasterio.open(
    "elevation.tif",
    "w",
    driver="GTiff",
    height=ROWS,
    width=COLUMNS,
    count=1,
    dtype="float32",
    crs="EPSG:32643",
    transform=utm,
    compress="deflate",
    predictor=3,
) as file:
    file.write(elevation.round(1), 1)
