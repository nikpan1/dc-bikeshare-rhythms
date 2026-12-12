# DC bikeshare rhythms

**3,292,679 rentals** · Capital Bikeshare · Washington, DC · 2011–2012

[Explore the notebook](analiza.ipynb) · [Read the report in Polish](report/raport.pdf) · [Download the analysis and data](output/dc-bikeshare-rhythms.zip)

The busiest hour shifts from **17:00 Monday through Friday** to **13:00 on both weekend days**. Tuesday at 17:00 leads the week with an average of 549 rentals.

![Average rentals by hour, Monday through Sunday. Workdays have two busy periods around 08:00 and 17:00. Weekends have a broad midday peak.](figures/weekly-heatmap.png)

*Numbers mark each day's busiest hour. Averages use recorded hours and exclude holidays.*

## Who rides when?

Registered riders have a distinct **08:00 peak** on workdays. Casual rentals build toward 17:00. On weekends, **49% of casual rentals** happen between noon and 16:59.

![Registered rentals peak at 08:00 and 17:00 on workdays and at noon on weekends. Casual rentals peak at 17:00 on workdays and at 14:00 on weekends.](figures/hourly-profiles.png)

*Each line adds up to 100% of that group's rentals for that day type.*

## Who rides more on weekend mornings?

Between 07:00 and 09:59, weekend mornings had **28% more casual rentals** and **76% fewer registered rentals** than workday mornings, based on the median for each group.

![Median rentals per morning. Registered riders made 924.5 trips on workdays and 223.5 on weekends. Casual riders made 60 and 77 respectively.](figures/morning-rentals.png)

*Median trips per morning across 496 workdays and 210 weekend days. Each panel has its own scale.*

<details>
<summary><strong>Data checks and hourly shares</strong></summary>

| Rider group | Day type | Peak hour | Peak share | 07:00–09:59 | 12:00–16:59 |
| --- | --- | ---: | ---: | ---: | ---: |
| Registered | Workday | 17:00 | 11.75% | 23.70% | 21.36% |
| Registered | Weekend | 12:00 | 8.21% | 7.92% | 39.16% |
| Casual | Workday | 17:00 | 9.36% | 9.61% | 36.86% |
| Casual | Weekend | 14:00 | 10.21% | 5.27% | 48.92% |

The file covers 17,379 hours with 165 gaps. Comparisons exclude 21 holidays. Restricting the profiles to 443 complete workdays and 195 complete weekend days preserved all four peak hours. The largest hourly share change was 0.0653 percentage points.

</details>

<details>
<summary><strong>Reproduce the charts with Python 3.12</strong></summary>

Follow the [download instructions](data/README.md) to place `hour.csv` in `data/`. From the repository root, run the commands below. On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
jupyter nbconvert --to notebook --execute analiza.ipynb --output executed.ipynb
python figures/readme.py
```

The notebook generates the hourly profiles. The final command creates the weekly heatmap and morning comparison. For interactive use, run `jupyter lab analiza.ipynb`.

If your home directory is read-only, set these paths before running Jupyter in the same shell.

```sh
export JUPYTER_CONFIG_DIR="$PWD/.venv/jupyter-config" JUPYTER_RUNTIME_DIR="$PWD/.venv/runtime"
export IPYTHONDIR="$PWD/.venv/ipython" XDG_CACHE_HOME="$PWD/.venv/cache"
export XDG_DATA_HOME="$PWD/.venv/data" XDG_CONFIG_HOME="$PWD/.venv/config"
```

</details>

Data by Hadi Fanaee-T (2013) · [UCI Bike Sharing Dataset](https://doi.org/10.24432/C5W894) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
