# Sales Forecasting

A Python and pandas project that compares three simple methods for forecasting daily unit sales.

## Forecasting methods

- **Previous-day baseline:** Use the previous day's actual sales as today's forecast.
- **2-day moving average:** Use the mean sales of the previous two days.
- **3-day moving average:** Use the mean sales of the previous three days.

The script reads `daily_sales.csv`, parses the dates and sorts the records chronologically. For each evaluation date, the forecast uses only earlier sales records. All three methods are evaluated on the same dates so their errors can be compared directly.

## Run locally

Requirements: Python 3 and pandas.

From the repository folder, run:

```bash
python -m pip install pandas
python forecast_practice.py
```

If you are using a local virtual environment on Windows PowerShell, you can run the script directly with:

```powershell
.\.venv\Scripts\python.exe forecast_practice.py
```

## Sample results

The included CSV contains six daily records. The common evaluation period is 4–6 November 2026 because the 3-day moving average needs three earlier observations.

| Method | Mean absolute error (units) |
| --- | ---: |
| 2-day moving average | 1.167 |
| 3-day moving average | 1.222 |
| Previous-day baseline | 1.333 |

Mean absolute error (MAE) is the average absolute difference between the forecast and the actual sales. The 2-day moving average had the lowest MAE over these three evaluation dates. A longer evaluation period would help determine whether that advantage holds.