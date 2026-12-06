# Group work 4: Pie chart
#
# A pie chart shows how a whole is divided into parts. Here: the share of each
# tree species in a forest today, and a forecast for 2075, in which spruce
# declines because of drought.
#
# Your task: show both as pie charts side by side.
# - two pies in one figure: "Today" and "Forecast 2075"
# - the species as labels, the percentages written in the slices
# - the same colour for the same species in both pies
# - a title for each pie and one for the whole figure
#
# Where to look: matplotlib.org/stable/gallery, section "Pie and polar charts"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

# --- Data (invented example values) ---

species = ["Spruce", "Beech", "Pine", "Oak", "Other"]
share_today = [35, 25, 15, 10, 15]   # per cent
share_2075 = [10, 30, 10, 25, 25]    # per cent (forecast)
colours = ["tab:green", "tab:olive", "tab:brown", "tab:orange", "tab:gray"]

# --- Your plot ---
