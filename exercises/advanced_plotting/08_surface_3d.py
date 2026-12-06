# Group work 8: 3D surface plot
#
# How many animals are added per year? In the logistic model, this depends on
# the population size N and the growth rate r:
#     growth = r * N * (1 - N / K)
# A surface plot shows the growth for all combinations of N and r.
#
# Your task: show the growth as a 3D surface.
# - x-axis: population size N, y-axis: growth rate r, z-axis: growth per year
# - a colour map on the surface
# - labels for all three axes, a title
# - Question for your presentation: at which N is the growth highest?
#
# Where to look: matplotlib.org/stable/gallery, section "3D plotting"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

import numpy as np

# --- Data ---

K = 500
N_values = np.linspace(0, K, 50)        # population size: 0 to 500
r_values = np.linspace(0.1, 0.6, 50)    # growth rate: 0.1 to 0.6

# All combinations of N and r as a grid:
# N and R are tables with 50 x 50 values each
N, R = np.meshgrid(N_values, r_values)

# Growth for every point of the grid
growth = R * N * (1 - N / K)

# --- Your plot ---
