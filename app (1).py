
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="City AQI Dashboard",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 City Air Quality Index (AQI) Dashboard")
st.write("Explore air quality and pollution levels across Indian cities.")

df = pd.read_csv("data/city_day_cleaned.csv")

# Sidebar city filter
cities = ["All Cities"] + sorted(df["City"].dropna().unique().tolist())
selected_city = st.sidebar.selectbox("Select City", cities)

if selected_city != "All Cities":
    data = df[df["City"] == selected_city]
else:
    data = df

# AQI summary
st.subheader("Air Quality Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Average AQI", round(data["AQI"].mean(), 2))
col2.metric("Highest AQI", round(data["AQI"].max(), 2))
col3.metric("Lowest AQI", round(data["AQI"].min(), 2))

# AQI trend
st.subheader("AQI Trend Over Time")

data["Date"] = pd.to_datetime(data["Date"])
daily_aqi = data.groupby("Date")["AQI"].mean()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(daily_aqi.index, daily_aqi.values)
ax.set_xlabel("Date")
ax.set_ylabel("AQI")
ax.set_title("AQI Trend")
ax.grid(True)

st.pyplot(fig)

# Pollutant levels
st.subheader("Average Pollutant Levels")

pollutants = ["PM2.5", "PM10", "NO2", "NH3", "CO", "SO2", "O3"]
pollution = data[pollutants].mean()

st.bar_chart(pollution)

# Dataset
st.subheader("AQI Dataset")
st.dataframe(data)
