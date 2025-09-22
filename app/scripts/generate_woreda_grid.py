import geopandas as gpd
import pandas as pd
from shapely.geometry import Point
import numpy as np
import os

os.environ["SHAPE_RESTORE_SHX"] = "YES"  # restore missing .shx if needed

def generate_grid(shapefiles_with_regions, spacing_km=5, outfile="app/data/woreda_points_5km.csv"):
    """
    shapefiles_with_regions: list of tuples (shapefile_path, region_name)
    """
    all_points = []

    for shapefile, region in shapefiles_with_regions:
        gdf = gpd.read_file(shapefile)

        # If CRS is missing, set it (assume WGS84 lat/lon)
        if gdf.crs is None:
            gdf = gdf.set_crs(epsg=4326)
        gdf = gdf.to_crs(epsg=32637)  # UTM zone for Ethiopia

        for idx, row in gdf.iterrows():
            poly = row.geometry
            # use region + index as the "name"
            name = f"{region}_{idx}"

            minx, miny, maxx, maxy = poly.bounds
            spacing_m = spacing_km * 1000

            xs = np.arange(minx, maxx, spacing_m)
            ys = np.arange(miny, maxy, spacing_m)

            for x in xs:
                for y in ys:
                    p = Point(x, y)
                    if poly.contains(p):
                        p_wgs84 = gpd.GeoSeries([p], crs=gdf.crs).to_crs(epsg=4326).geometry[0]
                        all_points.append({
                            "WOREDA_NAME": name,
                            "lat": p_wgs84.y,
                            "lon": p_wgs84.x
                        })

    pd.DataFrame(all_points).to_csv(outfile, index=False)
    print(f"Saved {len(all_points)} points → {outfile}")


if __name__ == "__main__":
    shapefiles_with_regions = [
        ("app/data/Afar_three_woreda.shp", "Afar"),
        ("app/data/Somali_threeworeda.shp", "Somali")
    ]
    generate_grid(shapefiles_with_regions)
