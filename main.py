import pandas as pd
import geopandas
from shapely.geometry import Point
import matplotlib.pyplot as plt
import numpy as np

# Synthetic Data - Replace with real data sources in a real application
# Demographic Data (Population, Income)
demographics_data = {
    'Location_ID': [1, 2, 3, 4, 5],
    'Latitude': [34.0522, 34.0600, 34.0700, 34.0400, 34.0550],
    'Longitude': [-118.2437, -118.2500, -118.2600, -118.2300, -118.2400],
    'Population': [5000, 7000, 6000, 4000, 5500],
    'Median_Income': [60000, 75000, 70000, 55000, 65000]
}
demographics_df = pd.DataFrame(demographics_data)

# Competitor Data (Number of Restaurants)
competitor_data = {
    'Location_ID': [1, 2, 3, 4, 5],
    'Num_Restaurants': [3, 5, 2, 1, 4]
}
competitor_df = pd.DataFrame(competitor_data)

# Accessibility Data (Walk Score - Higher is better)
accessibility_data = {
    'Location_ID': [1, 2, 3, 4, 5],
    'Walk_Score': [70, 85, 60, 90, 75]
}
accessibility_df = pd.DataFrame(accessibility_data)

# Merge DataFrames
merged_df = pd.merge(demographics_df, competitor_df, on='Location_ID')
merged_df = pd.merge(merged_df, accessibility_df, on='Location_ID')

# Feature Engineering (Example: Market Potential Score)
merged_df['Market_Potential'] = (merged_df['Population'] * merged_df['Median_Income'] * merged_df['Walk_Score']) / (merged_df['Num_Restaurants'] + 1)

# Geospatial Analysis (Create GeoDataFrame)
geometry = [Point(xy) for xy in zip(merged_df['Longitude'], merged_df['Latitude'])]
gdf = geopandas.GeoDataFrame(merged_df, geometry=geometry, crs="EPSG:4326") # WGS 84 coordinate system

# Identify Optimal Location (Highest Market Potential)
optimal_location = gdf.loc[gdf['Market_Potential'].idxmax()]

# Print Results
print("Optimal Location:")
print(optimal_location)

# Visualization (Simple Scatter Plot)
plt.figure(figsize=(8, 6))
plt.scatter(gdf['Longitude'], gdf['Latitude'], c=gdf['Market_Potential'], cmap='viridis', s=50)
plt.colorbar(label='Market Potential')
plt.scatter(optimal_location['Longitude'], optimal_location['Latitude'], color='red', marker='*', s=200, label='Optimal Location')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('Restaurant Location Analysis')
plt.legend()
plt.grid(True)
plt.show()