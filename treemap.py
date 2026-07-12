import leafmap.foliumap as leafmap
import random
import webbrowser
import os

# Create the map centered on Pakistan
m = leafmap.Map(
    center=[30.3753, 69.3451],
    zoom=6
)

# Add Esri satellite imagery
m.add_basemap("Esri.WorldImagery")

# Tree information
species = [
    "Neem",
    "Mango",
    "Pine",
    "Eucalyptus",
    "Acacia",
    "Banyan"
]

health_status = [
    "Excellent",
    "Good",
    "Average",
    "Poor"
]


def generate_tree():
    """Generate a random tree within Pakistan."""

    latitude = random.uniform(24.5, 37.1)
    longitude = random.uniform(61.0, 77.8)

    tree = {
        "lat": latitude,
        "lon": longitude,
        "species": random.choice(species),
        "year": random.randint(2018, 2025),
        "health": random.choice(health_status),
    }

    return tree


# Number of trees to generate
number_of_trees = 100

print("Generating tree locations...\n")

for i in range(number_of_trees):

    tree = generate_tree()

    popup_text = f"""
    <b>Tree #{i+1}</b><br>
    🌳 Species: {tree['species']}<br>
    📅 Planted: {tree['year']}<br>
    💚 Health: {tree['health']}
    """

    m.add_marker(
        location=[tree["lat"], tree["lon"]],
        popup=popup_text,
    )

print(f"{number_of_trees} trees added successfully.")

# Save the interactive map
filename = "tree_plantation_map.html"

m.to_html(filename)

# Open automatically in browser
webbrowser.open("file://" + os.path.abspath(filename))

print(f"\nMap saved successfully as '{filename}'")
print("Opening map in your default web browser...")
