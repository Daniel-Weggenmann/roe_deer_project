# Group work 6: Contour plot
#
# How well does a tree species grow at a given temperature and precipitation?
# A contour plot shows a value (here: habitat suitability, 0 to 1) for every
# combination of two variables, like the height lines on a map.
#
# Your task: show the habitat suitability as a filled contour plot.
# - x-axis: temperature, y-axis: precipitation, colour: suitability
# - a colour bar with a label
# - one black contour line where the suitability is 0.5
# - two points: the study site today and in 2050
# - axis labels, title, legend
#
# Where to look: matplotlib.org/stable/gallery, section "Images, contours and fields"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

import numpy as np

# --- Data (simplified example model) ---

temperature = np.linspace(0, 20, 100)         # mean annual temperature (°C)
precipitation = np.linspace(400, 1400, 100)   # annual precipitation (mm)

# All combinations of temperature and precipitation as a grid:
# T and P are tables with 100 x 100 values each
T, P = np.meshgrid(temperature, precipitation)

# Suitability for every point of the grid: 1 at the optimum (8 °C, 900 mm),
# smaller further away
suitability = np.exp(-((T - 8) / 3) ** 2 - ((P - 900) / 250) ** 2)

# Climate of the study site: (temperature, precipitation)
site_today = (8.5, 780)
site_2050 = (11, 650)   # warmer and drier

# --- Your plot ---
