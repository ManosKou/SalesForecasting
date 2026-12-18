from pathlib import Path

import pandas as pd


def load_sales(csv_path):
    sales = pd.read_csv(csv_path)
    sales["date"] = pd.to_datetime(sales["date"], format="%Y-%m-%d")
    return sales.sort_values("date")


def evaluate_forecasts(ordered_sales, window_size=3):
    if window_size < 1:
        raise ValueError("Window size must be at least 1.")

    minimum_records = window_size + 1
    if len(ordered_sales) < minimum_records:
        raise ValueError(
            f"At least {minimum_records} sales records are required "
            "to evaluate the forecasts."
        )

    results = []

    for i in range(window_size, len(ordered_sales)):
        previous_days = ordered_sales.iloc[i - window_size:i]
        prediction = previous_days["units"].mean()
        actual = ordered_sales["units"].iloc[i]
        yesterday_prediction = ordered_sales["units"].iloc[i - 1]
        forecast_date = ordered_sales["date"].iloc[i]

        results.append({
            "date": forecast_date,
            "actual": actual,
            "moving_average_prediction": prediction,
            "yesterday_prediction": yesterday_prediction,
        })

    results_table = pd.DataFrame(results)

    results_table["moving_average_error"] = (
        results_table["actual"] - results_table["moving_average_prediction"]
    ).abs()

    results_table["yesterday_error"] = (
        results_table["actual"] - results_table["yesterday_prediction"]
    ).abs()

    return results_table


def main():
    csv_path = Path(__file__).resolve().with_name("daily_sales.csv")
    ordered_sales = load_sales(csv_path)

    forecasts_2 = evaluate_forecasts(ordered_sales, window_size=2)
    forecasts_3 = evaluate_forecasts(ordered_sales, window_size=3)
    forecasts_4 = evaluate_forecasts(ordered_sales, window_size=4)
    

    first_common_date = forecasts_4["date"].min()
    mask_2 = forecasts_2["date"] >= first_common_date
    forecasts_2_common = forecasts_2[mask_2]
    mask_3 = forecasts_3["date"] >= first_common_date
    forecasts_3_common = forecasts_3[mask_3]

    

    forecasts_2_mae = forecasts_2_common["moving_average_error"].mean()
    forecasts_3_mae = forecasts_3_common["moving_average_error"].mean()
    forecasts_4_mae = forecasts_4["moving_average_error"].mean()
    yesterday_mae = forecasts_4["yesterday_error"].mean()

    print(f"Evaluation dates: {first_common_date:%Y-%m-%d} to "
          f"{forecasts_3['date'].max():%Y-%m-%d}")
    print(f"2-day moving average MAE: {forecasts_2_mae:.3f}")
    print(f"3-day moving average MAE: {forecasts_3_mae:.3f}")
    print(f"4-day moving average MAE: {forecasts_4_mae:.3f}")
    print(f"Previous-day baseline MAE: {yesterday_mae:.3f}")


if __name__ == "__main__":
    main()