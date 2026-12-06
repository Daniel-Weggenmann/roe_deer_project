# Group work 1: Polar plot
#
# Camera traps record when roe deer walk past. A day is a circle (0 to 24 h),
# so a polar plot shows the daily rhythm better than a normal plot:
# 23 h and 0 h lie next to each other.
#
# Your task: show the detections per hour as bars on a polar plot.
# - one bar per hour, 24 bars in a full circle
# - 0 h at the top, clockwise like a clock
# - the hours as labels around the circle (e.g. every 3 hours: 0 h, 3 h, ...)
# - a title
#
# Where to look: matplotlib.org/stable/gallery, section "Pie and polar charts"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

import math

# --- Data (invented example values) ---

# Detections per hour: 0 h, 1 h, ..., 23 h
detections = [3, 2, 2, 4, 8, 14, 12, 6, 3, 2, 1, 1,
              1, 1, 2, 2, 4, 9, 15, 13, 7, 5, 4, 3]

# Each hour as an angle in radians (full circle = 2 pi)
angles = [2 * math.pi * hour / 24 for hour in range(24)]
bar_width = 2 * math.pi / 24   # width of one bar: one hour

# --- Your plot ---
