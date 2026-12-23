"""One-month-ahead historical regression experiments."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parent

def run():
    folder = ROOT
    data = pd.read_csv(folder / "history.csv", parse_dates=["date"]).set_index("date")
    series = data.value.sort_index().asfreq("MS")
    if series.isna().any():
        raise ValueError("Expected one observation per consecutive calendar month.")
    dates = series.index.append(pd.DatetimeIndex([series.index[-1] + pd.offsets.MonthBegin()]))
    values = series.reindex(dates)
    features = pd.DataFrame(index=dates)
    features["previous_month"] = values.shift(1)
    features["three_month_mean"] = values.shift(1).rolling(3).mean()
    features["six_month_mean"] = values.shift(1).rolling(6).mean()
    baseline = features.previous_month
    unit = "USD"
    usable = features.dropna().index.intersection(series.index)
    split = int(.8 * len(usable))
    train, test = usable[:split], usable[split:]
    model = LinearRegression().fit(features.loc[train], series.loc[train])
    result = pd.DataFrame({"actual":series.loc[test],"regression":model.predict(features.loc[test]),
                           "baseline":baseline.loc[test]},index=test)
    result.index.name = "date"
    result.to_csv(folder/"holdout.csv")
    metrics = pd.DataFrame([{"method":key,"MAE":mean_absolute_error(result.actual,result[key]),
                             "RMSE":np.sqrt(mean_squared_error(result.actual,result[key]))}
                            for key in ["regression","baseline"]])
    metrics.to_csv(folder/"metrics.csv",index=False)
    fig, ax = plt.subplots(figsize=(9,4))
    for col in result:
        ax.plot(result.index,result[col],label=col,linewidth=1.5)
    ax.set(title='Stock Price Predictor | One-month-ahead holdout',ylabel=unit,xlabel="Historical observation date")
    ax.legend(); fig.tight_layout(); fig.savefig(folder/"holdout.png",dpi=150); plt.close(fig)
    print(metrics.round(3).to_string(index=False))


if __name__ == "__main__":
    run()
