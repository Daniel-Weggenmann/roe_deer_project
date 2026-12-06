# Step 1: write the roe deer counts of the forest district
# Tannenberg into a text file in the folder data/.
# One line per year: year,count

years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
counts = [31, 36, 42, 39, 47, 52, 58, 55]

with open("data/tannenberg_counts.txt", "w") as f:
    for i in range(len(years)):
        f.write(f"{years[i]},{counts[i]}\n")

print("Saved", len(years), "lines in data/tannenberg_counts.txt")
