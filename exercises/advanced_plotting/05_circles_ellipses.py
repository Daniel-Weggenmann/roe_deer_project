# Group work 5: Circles and ellipses
#
# A map of a study area (1000 m x 1000 m) with camera traps and the home
# ranges of three roe deer with GPS collars. Circles and ellipses are
# "patches": shapes that you add to a plot.
#
# Your task: draw the map.
# - each home range as a coloured, half-transparent ellipse
# - each camera trap as a marker with a circle around it (radius 60 m: the
#   area the camera can see)
# - x and y from 0 to 1000 m, with the same scale (circles must stay round)
# - axis labels, title, legend
#
# Where to look: matplotlib.org/stable/gallery, section "Shapes and collections"
#
# Copy this file into your folder day04 and write your code at the bottom.
# Run it in your venv with matplotlib.

# --- Data (invented example values) ---

# Camera traps (x and y in metres)
trap_x = [200, 450, 700, 300, 800]
trap_y = [250, 700, 400, 500, 800]
trap_radius = 60

# Home ranges: centre (x, y), width and height in metres, angle in degrees
home_ranges = [
    {"name": "Deer A", "centre": (300, 600), "width": 400, "height": 250, "angle": 30},
    {"name": "Deer B", "centre": (650, 350), "width": 300, "height": 200, "angle": -20},
    {"name": "Deer C", "centre": (750, 750), "width": 250, "height": 180, "angle": 60},
]
colours = ["tab:green", "tab:orange", "tab:purple"]

# --- Your plot ---
