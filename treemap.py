import leafmap.foliumap as leafmap
import random
import webbrowser
import os

m = leafmap.Map(center=[33.68, 73.04], zoom=6)

# basemap name;
m.add_basemap("Esri.WorldImagery")
# lat=latitude, lon=longitude
for i in range(100):
    lat = random.uniform(24.5, 37.1)
    lon = random.uniform(61.0, 77.8)

    m.add_marker(
        location=[lat, lon],
        popup="🌳 Tree Planted"
    )

# Save map
filename = "tree_map.html"
m.to_html(filename)

# Open in browser
webbrowser.open("file://" + os.path.abspath(filename))

print("Map saved as", filename)