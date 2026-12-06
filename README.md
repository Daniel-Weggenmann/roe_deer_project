# Roe deer project

Practice repository for the exercise "Project organisation" (Day 4) of the course
*A Primer in Scientific Programming*.

## What the project does

Every spring, the roe deer in the forest district Tannenberg are counted.
Two small scripts work with these counts (example data, 2018–2025):

1. `scripts/write_counts.py` writes the counts into the text file `data/tannenberg_counts.txt`.
2. `scripts/mean_count.py` reads this file, computes the mean count with numpy
   and writes it into `results/mean_count.txt`.

## Folders

```
roe_deer_project/
├── README.md           this file
├── requirements.txt    packages and versions
├── .gitignore          what Git ignores
├── scripts/            Python code
│   ├── write_counts.py
│   └── mean_count.py
└── exercises/          data and tasks for the group work (see below)
```

Not in the repository (see `.gitignore`), you create them yourself:

```
├── .venv/              virtual environment
├── data/               input data
├── results/            results, created by the scripts
└── figures/            plots (still empty)
```

## Set-up

1. Create the folders `data`, `results` and `figures` in the project folder.
2. Create a virtual environment `.venv` in the project folder and activate it.
3. Install the packages:

```
pip install -r requirements.txt
```

## Run

Open the project folder in VS Code and run the scripts with the Run button,
first `write_counts.py`, then `mean_count.py`. Or in the terminal, from the project folder:

```
python scripts/write_counts.py
python scripts/mean_count.py
```

## Careful

`mean_count.py` has **one bug**. Find it with the debugger in VS Code, fix it and commit the fix.

## Group work: advanced plotting

The folder `exercises/advanced_plotting/` has one file per plot type (`01_polar_plot.py` …
`09_animation.py`). Each file contains the example data and, as a comment, the task for your plot.
Copy the file of your pair into your folder `day04` and work there.
