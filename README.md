# DC bikeshare rhythms

How do hourly bike rental patterns differ between casual and registered riders in Washington, DC, on workdays and weekends?

**Registered riders have two distinct workday peaks, at 08:00 and 17:00.** Those hours account for 11.34% and 11.75% of their workday rentals. Casual rentals build through the day and also peak at 17:00. On weekends both curves flatten around midday, with registered riders peaking at noon and casual riders at 14:00.

![Hourly shares on workdays and weekends. Registered riders show two workday peaks. Casual riders concentrate nearly half their weekend rentals between noon and 16:59.](figures/hourly-profiles.png)

Each line shows how one group's rentals on one type of day are distributed across 24 hours. Every rental carries equal weight, so busier days contribute more. Each line sums to 100% before rounding. The chart counts trips, and a rider can take multiple trips.

| Rider group | Day type | Peak hour | Peak share | 07:00–09:59 | 12:00–16:59 |
| --- | --- | ---: | ---: | ---: | ---: |
| Registered | Workday | 17:00 | 11.75% | 23.70% | 21.36% |
| Registered | Weekend | 12:00 | 8.21% | 7.92% | 39.16% |
| Casual | Workday | 17:00 | 9.36% | 9.61% | 36.86% |
| Casual | Weekend | 14:00 | 10.21% | 5.27% | 48.92% |

## How busy is a typical morning?

For registered riders, the median number of rentals from 07:00 through 09:59 was **924.5 on workdays and 223.5 on weekends**. For casual riders the median rose from 60 to 77. Weekend mornings accounted for a smaller share of casual rentals even as the typical morning got busier. Nearly half of all casual weekend rentals fell between noon and 16:59.

These medians use 496 workdays and 210 weekend days with all three morning records. The workday peaks are consistent with commuting, though the data contain no trip purpose. The comparison pools seasons and weather conditions.

## Data quality and sensitivity

The 2011–2012 Capital Bikeshare file contains 3,292,679 rentals in 17,379 recorded hours. Hourly counts are right-skewed, with a median of 142 and a mean of 189.46. There are no duplicate date–hour pairs. The two rider counts add up to the reported total in every row.

The notebook separates 500 workdays, 210 weekend days and 21 holidays. Holidays contribute to the overall distribution only. The main profiles use all available hours, leaving 165 gaps unfilled. Restricting the comparison to **443 complete workdays and 195 complete weekend days** preserved all four peak hours and both morning comparisons. The largest absolute change in any hourly share was 0.0653 percentage points.

## Reproduce the analysis

1. From the project root, follow the [data instructions](data/README.md) to place `hour.csv` in `data/`. The analysis used the linked Udacity copy of the UCI file.
2. With Python 3.12, run the following commands in a POSIX shell. On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
jupyter nbconvert --to notebook --execute analiza.ipynb --output executed.ipynb
```

The last command checks the data and profile totals, writes a notebook with results and regenerates four PNG files in `figures/`, including both languages of the main chart. For interactive use, run `jupyter lab analiza.ipynb` and choose **Restart Kernel and Run All Cells**.

If your home directory is read-only, set writable paths before running Jupyter in the same shell.

```sh
export JUPYTER_CONFIG_DIR="$PWD/.venv/jupyter-config" JUPYTER_RUNTIME_DIR="$PWD/.venv/runtime"
export IPYTHONDIR="$PWD/.venv/ipython" XDG_CACHE_HOME="$PWD/.venv/cache"
export XDG_DATA_HOME="$PWD/.venv/data" XDG_CONFIG_HOME="$PWD/.venv/config"
```

**Source**

Hadi Fanaee-T (2013), [Bike Sharing Dataset](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Coursework

The Polish [notebook](analiza.ipynb) applies the date handling and grouped summaries from lessons 1–2 and *temat 1*, along with the Matplotlib and Seaborn techniques from lessons 3–4, *temat 2* and *seaborn* in [resources](resources/). The [submission archive](output/dc-bikeshare-rhythms.zip) includes the Polish PDF report, executed notebook, instructions, dependencies list and hourly data.
