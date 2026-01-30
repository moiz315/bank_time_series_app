import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Bank Time Series Analysis", layout="wide")

st.title("📊 Bank Time Series Analysis Dashboard")
st.markdown("**Dataset Based Financial Time Series Visualization**")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/bank_data.csv")
    return df

df = load_data()

# Show dataset
st.subheader("📁 Dataset Preview")
st.dataframe(df.head())

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])
df.sort_values('Date', inplace=True)

# Sidebar controls
st.sidebar.header("⚙️ Controls")

ma_window = st.sidebar.slider("Moving Average Window", 5, 50, 20)

# ---------------------------
# PRICE TREND
# ---------------------------
st.subheader("📈 Closing Price Over Time")

fig, ax = plt.subplots()
ax.plot(df['Date'], df['Close'], label='Close Price')
ax.set_xlabel("Date")
ax.set_ylabel("Price")
ax.legend()
st.pyplot(fig)

# ---------------------------
# MOVING AVERAGE
# ---------------------------
st.subheader("📉 Moving Average Trend")

df['MA'] = df['Close'].rolling(window=ma_window).mean()

fig, ax = plt.subplots()
ax.plot(df['Date'], df['Close'], label='Close Price', alpha=0.6)
ax.plot(df['Date'], df['MA'], label=f'{ma_window}-Day MA', linewidth=2)
ax.set_xlabel("Date")
ax.set_ylabel("Price")
ax.legend()
st.pyplot(fig)

# ---------------------------
# VOLUME ANALYSIS
# ---------------------------
st.subheader("📊 Trading Volume Over Time")

fig, ax = plt.subplots()
ax.bar(df['Date'], df['Volume'])
ax.set_xlabel("Date")
ax.set_ylabel("Volume")
st.pyplot(fig)

# ---------------------------
# DAILY RETURNS
# ---------------------------
st.subheader("📈 Daily Returns Analysis")

df['Daily Return'] = df['Close'].pct_change() * 100

fig, ax = plt.subplots()
ax.plot(df['Date'], df['Daily Return'])
ax.axhline(0)
ax.set_xlabel("Date")
ax.set_ylabel("Daily Return (%)")
st.pyplot(fig)

# ---------------------------
# SUMMARY
# ---------------------------
st.subheader("📌 Key Insights")

st.write(f"📅 Data Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
st.write(f"💰 Highest Price: {df['Close'].max():.2f}")
st.write(f"📉 Lowest Price: {df['Close'].min():.2f}")
st.write(f"📊 Average Volume: {df['Volume'].mean():.0f}")