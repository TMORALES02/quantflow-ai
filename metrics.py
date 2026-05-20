import streamlit as st


def obtener_metricas(data):

    metrics = {

        "latest_price": round(
            data["Close"].iloc[-1],
            2
        ),

        "daily_return": round(
            data["Returns"].iloc[-1] * 100,
            2
        ),

        "volatility": round(
            data["Volatility"].iloc[-1] * 100,
            2
        ),

        "momentum": round(
            data["Momentum"].iloc[-1],
            2
        ),

        "zscore": round(
            data["ZScore"].iloc[-1],
            2
        ),

        "drawdown": round(
            data["Drawdown"].iloc[-1] * 100,
            2
        )

    }

    return metrics


def mostrar_metricas(metrics):

    st.subheader("Quant Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current Price",
        f"${metrics['latest_price']}"
    )

    col2.metric(
        "Daily Return",
        f"{metrics['daily_return']}%"
    )

    col3.metric(
        "Volatility",
        f"{metrics['volatility']}%"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Momentum",
        f"{metrics['momentum']}"
    )

    col5.metric(
        "Z-Score",
        f"{metrics['zscore']}"
    )

    col6.metric(
        "Drawdown",
        f"{metrics['drawdown']}%"
    )