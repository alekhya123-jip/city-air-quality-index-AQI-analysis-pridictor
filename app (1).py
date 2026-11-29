
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="City Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 City Air Quality Index Dashboard")
st.write("Explore air quality across Indian cities.")

# Load dataset from GitHub data folder
df = pd.read_csv("data/city_day_cleaned.csv")
df["Date"] = pd.to_datetime(df["Date"])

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

# Dataset
st.subheader("AQI Records")
st.dataframe(data, use_container_width=True)




