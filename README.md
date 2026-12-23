# Stock Price Predictor

Estimate each historical test month's IBM price using information available at the end of the preceding month.

## Data

IBM monthly historical price series from Matplotlib sample_data/Stocks.csv, credited in its header to Yahoo Finance. Retained dated month-start observations with reported IBM values. [Sample data](https://github.com/matplotlib/matplotlib/blob/main/lib/matplotlib/mpl-data/sample_data/Stocks.csv)

The analysis covers 390 consecutive monthly observations from January 1990 to June 2022.

## Method

Linear regression uses previous_month, three_month_mean, six_month_mean. After removing the initial lag window, the earliest 307 observations form the training set. The final 77 observations form the chronological test set. Each one-step prediction can use observations from earlier test months. Model coefficients remain fixed throughout testing. The baseline predicts the previous month's observed price.

## Results

| Method | Mean absolute error (USD) | Root mean squared error (USD) |
|---|---:|---:|
| regression | 5.760 | 7.642 |
| baseline | 5.794 | 7.754 |

The regression method had the lower average absolute error over this test period.

![Historical predictions and observations](holdout.png)

## Scope

Results describe one historical series and one holdout period. Error can change across locations, companies and time periods.

## Run from this project folder

```sh
python -m pip install -r requirements.txt
python analysis.py
```
