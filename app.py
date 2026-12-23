
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Stock Price Predictor",
    page_icon="📈",
    layout="wide"
)

ROOT = Path(__file__).resolve().parent

st.title("📈 Stock Price Predictor")
st.write("Predict the next month's stock price using Linear Regression.")

# Load historical data
data = pd.read_csv(ROOT / "history.csv", parse_dates=["date"])
data = data.sort_values("date")
prices = data["value"]

st.subheader("Historical Stock Data")
st.line_chart(data.set_index("date")["value"])

st.subheader("Enter Stock Price Information")

previous = st.number_input(
    "Previous month's stock price (USD)",
    min_value=0.01,
    value=float(prices.iloc[-1])
)

three_month = st.number_input(
    "Three-month average price (USD)",
    min_value=0.01,
    value=float(prices.tail(3).mean())
)

six_month = st.number_input(
    "Six-month average price (USD)",
    min_value=0.01,
    value=float(prices.tail(6).mean())
)

if st.button("Predict Next Month's Price"):
    # Load the same features used by the original project
    from sklearn.linear_model import LinearRegression

    features = pd.DataFrame({
        "previous_month": prices.shift(1),
        "three_month_mean": prices.shift(1).rolling(3).mean(),
        "six_month_mean": prices.shift(1).rolling(6).mean()
    })

    usable = features.dropna().index
    split = int(0.8 * len(usable))
    train = usable[:split]

    model = LinearRegression()
    model.fit(features.loc[train], prices.loc[train])

    new_input = pd.DataFrame([{
        "previous_month": previous,
        "three_month_mean": three_month,
        "six_month_mean": six_month
    }])

    prediction = model.predict(new_input)[0]

    st.success(f"Predicted next month's price: ${prediction:.2f}")
    st.caption("Experimental historical regression model. Not financial advice.")
