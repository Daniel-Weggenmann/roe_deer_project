# Group work 9: Animation
#
# A forecast of a roe deer population with the logistic model, with good and
# bad years: every year, the result is multiplied by a random factor around 1.
# An animation can draw the forecast year by year.
#
# Your task: animate the line of the population.
# - the line grows by one year in every frame
# - fixed axes: years 2025 to 2055, population 0 to 700
# - a dotted horizontal line for the capacity K
# - the current year in the title
# - axis labels
#
# Where to look: matplotlib.org/stable/gallery, section "Animation"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

import random

# --- Data (simulated) ---

random.seed(1)   # the same "random" years in every run

r = 0.4
K = 500
years = list(range(2025, 2056))   # 2025, 2026, ..., 2055
N = [50]                          # number of roe deer in 2025
for year in years[1:]:
    N_new = N[-1] + r * N[-1] * (1 - N[-1] / K)
    weather = random.normalvariate(1, 0.1)   # good and bad years
    N.append(N_new * weather)

# --- Your plot ---
