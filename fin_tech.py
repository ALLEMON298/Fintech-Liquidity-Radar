import streamlit as st
import yfinance as yf
import plotly.express as px
import pandas as pd
# Copyright (c) 2026 Adnan Omar Awad Allemon. All Rights Reserved.
st.set_page_config(page_title="FinTech Pro Analyzer", layout="wide")
st.title("?? Advanced FinTech Liquidity Radar")
ticker = st.sidebar.text_input("Enter Ticker:", "MSFT")
period = st.sidebar.selectbox("Select Period:", ["1y", "2y", "5y"])
if st.sidebar.button("Run Professional Analysis"):
    data = yf.Ticker(ticker).history(period=period)
    if not data.empty:
        data['MA20'] = data['Close'].rolling(window=20).mean()
        col1, col2, col3 = st.columns(3)
        col1.metric("Current Price", f"${data['Close'].iloc[-1]:.2f}")
        col2.metric("20-Day Avg", f"${data['MA20'].iloc[-1]:.2f}")
        col3.metric("Year High", f"${data['High'].max():.2f}")
        st.plotly_chart(px.line(data, y=['Close', 'MA20'], title=f"Trend Analysis: {ticker}", template="plotly_dark"), use_container_width=True)
        st.table(data[['Open', 'High', 'Low', 'Close']].tail(5))
        st.download_button("?? Download Dataset", data.to_csv().encode('utf-8'), f"{ticker}.csv", "text/csv")
        st.markdown("---")
        st.caption("Developed by: Dr. Adnan Omar Awad Allemon | Academic Research Tool c 2026")
    else:
        st.error("Invalid Ticker.")
