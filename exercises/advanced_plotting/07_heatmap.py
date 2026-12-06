# Group work 7: Heatmap
#
# A heatmap shows a table of numbers as colours. Here: a forecast of the
# number of roe deer in five forest districts for the years 2025 to 2035.
# Each district has its own growth rate r and capacity K (logistic model).
#
# Your task: show the table as a heatmap.
# - one row per district, one column per year
# - the district names on the y-axis, the years on the x-axis
# - a colour bar with a label
# - a title
#
# Where to look: matplotlib.org/stable/gallery, section "Images, contours and fields"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

# --- Data (invented example values) ---

districts = ["Eichwald", "Buchenhain", "Moosgrund", "Tannenberg", "Auwald"]
start = [50, 40, 30, 60, 80]          # number of roe deer in 2025
r_values = [0.4, 0.3, 0.5, 0.2, 0.35]
K_values = [500, 300, 400, 250, 450]
years = list(range(2025, 2036))       # 2025, 2026, ..., 2035

# Table: one row (list) per district, one value per year
table = []
for i in range(len(districts)):
    N = start[i]
    row = []
    for year in years:
        row.append(N)
        N = N + r_values[i] * N * (1 - N / K_values[i])
    table.append(row)

# --- Your plot ---
