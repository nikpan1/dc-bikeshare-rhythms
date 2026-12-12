# Hourly rentals

Download the [UCI archive](https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip) and extract **hour.csv** into this directory. Keep the original file name. The notebook reads `data/hour.csv` from the project root. The daily file lacks the hour of rental.

If UCI is inaccessible, run the following command from the project root to use the [Udacity copy](https://raw.githubusercontent.com/udacity/deep-learning-v2-pytorch/83d69f31047c0daa0d24c500eb3ba850c3380f89/project-bikesharing/Bike-Sharing-Dataset/hour.csv) used here.

```sh
curl -fL 'https://raw.githubusercontent.com/udacity/deep-learning-v2-pytorch/83d69f31047c0daa0d24c500eb3ba850c3380f89/project-bikesharing/Bike-Sharing-Dataset/hour.csv' -o data/hour.csv
```

The analysed file has 17,379 data rows. Its SHA-256 after converting CRLF line endings to LF is `b03a2d02e8c10f435c43c7f0b358b7e34a003afea53dbc37f0183f2763295133`.

Hadi Fanaee-T (2013), [Bike Sharing Dataset](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The hourly file contains aggregated Capital Bikeshare rentals in Washington, DC for 2011–2012.
