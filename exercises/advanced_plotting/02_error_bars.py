# Group work 2: Error bars
#
# Every year, roe deer are counted on several transects in the forest Eichwald.
# For each year, you have the mean of these counts and their standard
# deviation (sd). From 2026 on, a logistic model makes a forecast. The further
# it looks into the future, the larger the uncertainty.
#
# Your task: show the counts and the forecast with error bars.
# - counts: points with error bars (mean ± sd)
# - forecast: other colour and marker, with its own error bars
# - small caps at the ends of the error bars
# - axis labels, title, legend
#
# Where to look: matplotlib.org/stable/gallery, section "Statistics"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

# --- Data (invented example values) ---

# Counts: mean and sd of all transects per year
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
mean_counts = [52, 70, 88, 125, 150, 205, 241, 296]
sd_counts = [8, 10, 9, 14, 15, 18, 20, 22]

# Forecast with the logistic model, starting from the last count
r = 0.4
K = 500
forecast_years = [2026, 2027, 2028, 2029, 2030]
forecast = []
N = mean_counts[-1]
for year in forecast_years:
    N = N + r * N * (1 - N / K)
    forecast.append(N)
forecast_sd = [25, 40, 55, 70, 85]   # grows with every year

# --- Your plot ---
