import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd




# Load world shape data
world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))

# Sample data
data = {
    "Country": ["United States of America", "India", "China", "Brazil", "France", "Spain"],
    "Value": [100, 200, 300, 400, 200, 100]
}
df = pd.DataFrame(data)

# Correct the country names (if needed)
name_mapping = {
    "USA": "United States of America",
    "UK": "United Kingdom",
    "Russia": "Russian Federation"
}
df["Country"] = df["Country"].replace(name_mapping)

# Merge your data with the world shape data
merged = world.merge(df, how="left", left_on="name", right_on="Country")

# Plot the map
fig, ax = plt.subplots(1, 1, figsize=(15, 10))
world.plot(ax=ax, color="grey")

# Plot bubbles
merged.dropna(subset=["Value"]).apply(
    lambda row: ax.scatter(
        row.geometry.centroid.x,
        row.geometry.centroid.y,
        s=row["Value"],
        color="red",
        alpha=0.6,
        edgecolor="k"
    ),
    axis=1
)

# Add labels
for i, row in merged.iterrows():
    if not pd.isna(row["Value"]):
        if row['name'] == 'Spain':
            ax.text(row.geometry.centroid.x + 1, row.geometry.centroid.y, 'Spain', fontsize=8, ha="center")
        elif row['name'] == 'France':
            ax.text(row.geometry.centroid.x + 2, row.geometry.centroid.y+2.5, 'France', fontsize=8, ha="center")
        else:
            ax.text(row.geometry.centroid.x, row.geometry.centroid.y, row["name"],
                    fontsize=8, ha="center", color="black")

plt.title("Global Bubble Map (Corrected Names)")
plt.show()
