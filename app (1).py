
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="City Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 City Air Quality Index Dashboard")
st.write("Explore air quality across Indian cities.")

# Load dataset
df = pd.read_csv("data/city_day_cleaned.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Load prediction models
pm25_model = joblib.load("pm25_model.pkl")
aqi_model = joblib.load("aqi_model.pkl")

# City filter
st.sidebar.header("Filters")

cities = ["All Cities"] + sorted(df["City"].dropna().unique())
selected_city = st.sidebar.selectbox("Select City", cities)

if selected_city == "All Cities":
    data = df.copy()
else:
    data = df[df["City"] == selected_city].copy()

# AQI summary
st.subheader("Air Quality Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Average AQI", round(data["AQI"].mean(), 2))
col2.metric("Maximum AQI", round(data["AQI"].max(), 2))
col3.metric("Minimum AQI", round(data["AQI"].min(), 2))

# AQI trend
st.subheader("AQI Trend Over Time")

daily_aqi = data.groupby("Date")["AQI"].mean()
st.line_chart(daily_aqi)

# Pollutant analysis
st.subheader("Average Pollutant Levels")

pollutants = ["PM2.5", "PM10", "NO2", "NH3", "CO", "SO2", "O3"]
pollution = data[pollutants].mean()

st.bar_chart(pollution)

# Prediction section
st.header("🔮 Air Quality Prediction")
st.write("Enter pollutant values to predict PM2.5 and AQI.")

features = [
    "PM10", "NO", "NO2", "NOx",
    "NH3", "CO", "SO2", "O3"
]

def get_default(column):
    value = df[column].median()
    return float(value) if pd.notna(value) else 0.0

with st.form("prediction_form"):
    st.subheader("Enter Pollutant Values")

    pm_values = {}

    for column in features:
        pm_values[column] = st.number_input(
            column,
            min_value=0.0,
            value=get_default(column),
            key="pm_" + column
        )

    pm25_input = st.number_input(
        "PM2.5",
        min_value=0.0,
        value=get_default("PM2.5"),
        key="aqi_pm25"
    )

    predict_button = st.form_submit_button("Predict Air Quality")

if predict_button:
    pm25_input_data = pd.DataFrame(
        [[pm_values[col] for col in features]],
        columns=features
    )

    aqi_input_data = pd.DataFrame(
        [[pm25_input] + [pm_values[col] for col in features]],
        columns=["PM2.5"] + features
    )

    predicted_pm25 = pm25_model.predict(pm25_input_data)[0]
    predicted_aqi = aqi_model.predict(aqi_input_data)[0]

    col1, col2 = st.columns(2)

    col1.metric("Predicted PM2.5", round(float(predicted_pm25), 2))
    col2.metric("Predicted AQI", round(float(predicted_aqi), 2))

# Dataset
st.subheader("AQI Records")
st.dataframe(data, use_container_width=True)
