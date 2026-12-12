# DC bikeshare rhythms

How do hourly bike rental patterns differ between casual and registered riders in Washington, DC, on workdays and weekends?

## Analysis plan

Use the hourly Capital Bikeshare observations for 2011–2012 in Hadi Fanaee-T's [Bike Sharing Dataset](https://doi.org/10.24432/C5W894). Count rentals, since a rider can take multiple trips.

- Check calendar coverage, unique date–hour pairs and rider totals. Keep holidays separate from workdays and weekends.
- Describe the distribution of hourly rentals and compare daily totals from 07:00 to 09:59 on days with all three morning hours.
- For each rider group and day type, calculate each hour's share of rentals. Check that each profile sums to 100% and repeat the comparison on dates with all 24 hours.

## Coursework and submission

The **Analiza i wizualizacja danych** materials in [resources](resources/) provide the methods. Lessons 1–2 and *temat 1* cover filtering, dates, grouped summaries and derived variables in pandas. Lessons 3–4, *temat 2* and *seaborn* show how to compare distributions and time series with labelled charts. This project applies those techniques in a descriptive analysis.

The English README will present the main chart, findings and reproduction steps. The submission in `output/` will bundle a Polish report, an executable notebook and instructions for running it after extraction.
