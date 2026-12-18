# Sales Forecasting

A Python and pandas project that compares four simple methods for forecasting daily unit sales.

## Forecasting methods

- **Previous-day baseline:** Use the previous day's actual sales as today's forecast.
- **2-day moving average:** Use the mean sales of the previous two days.
- **3-day moving average:** Use the mean sales of the previous three days.
- **4-day moving average:** Use the mean sales of the previous four days.

The script reads `daily_sales.csv`, parses the dates and sorts the records chronologically. For each evaluation date, the forecast uses only earlier sales records. All four methods are evaluated on the same dates so their errors can be compared directly.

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

The included CSV contains six daily records. The common evaluation period is
5–6 November 2026 because the 4-day moving average requires four earlier observations.

| Method | Mean absolute error (units) |
| --- | ---: |
| 2-day moving average | 0.750 |
| 3-day moving average | 0.333 |
| 4-day moving average | 0.375 |
| Previous-day baseline | 1.500 |

Mean absolute error (MAE) is the average absolute difference between predicted
and actual sales. The 3-day moving average had the lowest MAE over these two
evaluation dates. A longer evaluation period would help determine whether that
advantage holds.