# Leaf-Map-Project( Tree Plantation Mapping)

## Overview

This project demonstrates how to create an interactive **tree plantation map** in Python using the **Leafmap** library with **Esri World Imagery** as the satellite basemap. Tree locations are displayed as interactive markers with pop-up information.

The project is intended for learning GIS visualization and can serve as a foundation for larger applications involving tree inventory, plantation management, or AI-based tree detection.

---

## Features

* Interactive satellite map using **Esri World Imagery**
* Display tree plantation locations as map markers
* Custom pop-up information for each tree
* Random or predefined tree coordinates
* Easy to extend with GIS datasets and machine learning outputs

---

## Technologies Used

* Python
* Leafmap
* Folium
* Pandas
* Random

---

## Installation

Install the required libraries:

```bash
pip install leafmap pandas folium
```

If you are using Conda:

```bash
conda install -c conda-forge leafmap
```

---

## Project Structure

```text
Tree-Plantation-Mapping/
│
├── treemap.py
├── README.md
└── requirements.txt
```

## How It Works

1. Create an interactive map.
2. Load the Esri World Imagery satellite basemap.
3. Generate or provide tree GPS coordinates.
4. Add markers for each tree.
5. Display the map (Jupyter Notebook) or export it to HTML if running as a Python script.

---

## Output

<img width="635" height="434" alt="image" src="https://github.com/user-attachments/assets/1213e383-3bdd-49d5-bfbb-b4764b99ceb5" />

## Applications

* Tree plantation monitoring
* Forestry management
* Urban green space mapping
* Environmental studies
* GIS education
* Smart agriculture

---

## Future Improvements

* Import tree locations from GPS devices
* Display plantation boundaries
* Filter trees by species or health
* Add clustering for thousands of trees
* Integrate drone or satellite imagery
* Connect with AI models (YOLO, DeepForest, Segment Anything) for automatic tree detection

---

## Notes

* Running the project in a **Jupyter Notebook** displays the interactive map directly.
* Running it as a standard **Python (.py)** script requires exporting the map to HTML because Leafmap/Folium generate web-based interactive maps.

---

## Author
Nosheen Nasir
