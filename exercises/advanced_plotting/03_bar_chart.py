# Group work 3: Bar chart
#
# Bar charts compare values between groups, here: forest districts.
# For each district, you have the roe deer count of 2025 and a forecast for
# 2026 (one step of the logistic model).
#
# Your task: show count and forecast as grouped bars.
# - two bars side by side per district: count 2025 and forecast 2026
# - the names of the districts on the x-axis
# - the value written on top of each bar
# - y-axis label, title, legend
#
# Where to look: matplotlib.org/stable/gallery, section "Lines, bars and markers"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

# --- Data (invented example values) ---

districts = ["Eichwald", "Buchenhain", "Moosgrund", "Tannenberg", "Auwald"]
counts_2025 = [296, 180, 95, 240, 410]

# Forecast for 2026: one step of the logistic model
r = 0.4
K = 500
forecast_2026 = []
for N in counts_2025:
    forecast_2026.append(round(N + r * N * (1 - N / K)))

# --- Your plot ---
