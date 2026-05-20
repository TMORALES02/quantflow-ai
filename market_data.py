import yfinance as yf
import streamlit as st

@st.cache_data(ttl=3600)
def descargar_datos(ticker, periodo="10y", intervalo="1d"):

    data = yf.download(
        ticker,
        period=periodo,
        interval=intervalo,
        auto_adjust=True
    )

    data.columns = data.columns.get_level_values(0)

    if data.empty:
        raise ValueError(f"No data found for ticker: {ticker}")

    data.dropna(inplace=True)

    return data