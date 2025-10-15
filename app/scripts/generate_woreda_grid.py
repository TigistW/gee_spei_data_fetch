# import geopandas as gpd
# import pandas as pd
# from shapely.geometry import Point
# import numpy as np
# import os

# os.environ["SHAPE_RESTORE_SHX"] = "YES"  # restore missing .shx if needed

# def generate_grid(shapefiles_with_regions, spacing_km=5, outfile="app/data/woreda_points_5km.csv"):
#     """
#     shapefiles_with_regions: list of tuples (shapefile_path, region_name)
#     """
#     all_points = []

#     for shapefile, region in shapefiles_with_regions:
#         gdf = gpd.read_file(shapefile)

#         # If CRS is missing, set it (assume WGS84 lat/lon)
#         if gdf.crs is None:
#             gdf = gdf.set_crs(epsg=4326)
#         gdf = gdf.to_crs(epsg=32637)  # UTM zone for Ethiopia

#         for idx, row in gdf.iterrows():
#             poly = row.geometry
#             # use region + index as the "name"
#             name = f"{region}_{idx}"

#             minx, miny, maxx, maxy = poly.bounds
#             spacing_m = spacing_km * 1000

#             xs = np.arange(minx, maxx, spacing_m)
#             ys = np.arange(miny, maxy, spacing_m)

#             for x in xs:
#                 for y in ys:
#                     p = Point(x, y)
#                     if poly.contains(p):
#                         p_wgs84 = gpd.GeoSeries([p], crs=gdf.crs).to_crs(epsg=4326).geometry[0]
#                         all_points.append({
#                             "WOREDA_NAME": name,
#                             "lat": p_wgs84.y,
#                             "lon": p_wgs84.x
#                         })

#     pd.DataFrame(all_points).to_csv(outfile, index=False)
#     print(f"Saved {len(all_points)} points → {outfile}")


# if __name__ == "__main__":
#     shapefiles_with_regions = [
#         ("app/data/Afar_three_woreda.shp", "Afar"),
#         ("app/data/Somali_threeworeda.shp", "Somali")
#     ]
#     generate_grid(shapefiles_with_regions)

import geopandas as gpd
import pandas as pd
from shapely.geometry import Point
import numpy as np
import os

def generate_grid(geojson_with_regions, spacing_km=5, outfile="/home/tigist/gee_spei_data_fetch/app/data/woreda_points_5km_geojson.csv", target_woredas=None ):
    all_points = []

    for geojson, region in geojson_with_regions:
        gdf = gpd.read_file(geojson)

        # If CRS is missing, set it (assume WGS84 lat/lon)
        if gdf.crs is None:
            gdf = gdf.set_crs(epsg=4326)
        gdf = gdf.to_crs(epsg=32637)  # UTM zone for Ethiopia

        # 🔹 Filter for selected woredas only, using "name" property
        if target_woredas:
            gdf = gdf[gdf["name"].isin(target_woredas)]

        for idx, row in gdf.iterrows():
            poly = row.geometry
            woreda_name = row["name"]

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
                            "REGION": region,
                            "WOREDA_NAME": woreda_name.split()[0],
                            "lat": p_wgs84.y,
                            "lon": p_wgs84.x
                        })

    pd.DataFrame(all_points).to_csv(outfile, index=False)
    print(f"Saved {len(all_points)} points → {outfile}")



if __name__ == "__main__":
    geojson_with_regions = [
        ("/home/tigist/gee_spei_data_fetch/app/data/afar_woredas.geojson", "Afar"),
        ("/home/tigist/gee_spei_data_fetch/app/data/somali_woredas.geojson", "Somali")
    ]
    target_woredas = [
        "Ewa Woreda",
        "Godey Woreda",
        "Hargele Woreda",
        "Fik Woreda",
        "Elidar Woreda",
        "Kori Woreda",
        "Bidu Woreda",
    ]

    generate_grid(
        geojson_with_regions,
        spacing_km=5,
        outfile="/home/tigist/gee_spei_data_fetch/app/data/woreda_points_5km_geojson_filtered_new.csv",
        target_woredas=target_woredas
    )
