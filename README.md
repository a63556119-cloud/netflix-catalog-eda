# Netflix catalog EDA

**Did Netflix add fewer titles in 2021?** A simple annual count suggests a slowdown. But this snapshot ends on September 25, 2021. Comparing January through August in both years reverses the direction. The dataset records **1,315 additions in 2021 versus 1,221 in 2020**, a **7.7% increase**.

[Read the executed notebook](netflix_eda.ipynb) · [Inspect the comparison table](tables/jan_aug.csv) · [Get the dataset](data/README.md)

![Full-year totals alongside cumulative January to August additions in 2020 and 2021](figures/additions.png)

## Where did the difference come from?

| Titles added in January–August | 2020 | 2021 | Change | Relative change |
|---|---:|---:|---:|---:|
| Movies | 849 | 875 | +26 | +3.1% |
| TV shows | 372 | 440 | +68 | +18.3% |
| All titles | 1,221 | 1,315 | +94 | +7.7% |

Series accounted for 68 of the 94 additional titles, or 72.3% of the difference. Movies still represented 69.6% of all 8,807 titles in the snapshot.

## Data quality decisions

- Verified that all 8,807 title IDs are unique. Kept titles with missing directors or cast.
- Trimmed whitespace before parsing dates. This recovered 88 dates. Only the ten genuinely missing dates were excluded from time comparisons.
- Split country and category lists, stripped spaces and counted each title once per label. Co-productions can count toward multiple countries. The 831 titles without a country were excluded from country rankings.
- Treated three minute strings in the rating field as displaced movie runtimes. The median stayed at 98 minutes when those records were excluded. Seven classification values remain missing.

[Quality audit](tables/quality.csv) · [Annual counts](tables/annual.csv) · [Country credits](tables/countries.csv) · [Category counts](tables/categories.csv) · [Ratings](tables/ratings.csv)

## Catalog composition

India ranks second with 1,046 credits, including 962 movies and 84 TV shows. The country label describes a production credit. It does not identify the viewer's location.

![Most frequent country and category labels](figures/credits.png)

Among 6,131 movies, 3,937 run between 80 and 120 minutes inclusive. Age ratings describe content classifications. There are no viewer review scores in this dataset.

![Classification counts and movie runtime histogram](figures/runtime.png)

## Reproduce the analysis

Tested with Python 3.12 on Linux. The notebook contains saved outputs and can be read on GitHub without installing anything.

1. Put the [specified CSV](data/README.md) in the data folder.
2. Open a terminal at the repository root. Create a virtual environment with `python -m venv .venv`. On Windows you can use `py -3.12 -m venv .venv`.
3. Activate with `source .venv/Scripts/activate` in Windows Git Bash, or `source .venv/bin/activate` on Linux/macOS.
4. Run the following commands.

```bash
python -m pip install -r requirements.txt
python run.py
```

The runner executes each notebook code cell in order with IPython, checks the input fingerprint and key results, and refreshes the notebook outputs, three PNG figures and six summary tables. To edit interactively, install JupyterLab in that environment and open the notebook from this directory.

## Limits and next steps

The data describes records retained in a historical snapshot. Missing or removed titles may affect earlier years. A series counts once regardless of episode count. A comparison of additions cannot establish audience demand, total viewing time or net growth. A follow-up could compare monthly snapshots for a fixed region and track removals separately.

**Source** · [Shivam Bansal, Netflix Movies and TV Shows, Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows). The raw file is excluded from Git. This independent project is unaffiliated with Netflix.

**Project note** · This revision builds on an existing exploratory notebook with AI assistance for cleaning checks, analysis, visualization and documentation.
