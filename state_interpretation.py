import pandas as pd
import streamlit as st

def interpretar_estados(data):

    state_summary = (

        data.groupby("Hidden_State")

        .agg({

            "Returns": "mean",

            "Volatility": "mean",

            "Momentum": "mean",

            "Drawdown": "mean"

        })

        .round(4)
    )

    state_summary["Description"] = state_summary.apply(
        generar_descripcion_estado,
        axis=1
    )

    return state_summary


def mostrar_interpretacion_estados(state_summary):

    st.subheader("Hidden State Interpretation")

    st.dataframe(state_summary)

def generar_descripcion_estado(row):

    returns = row["Returns"]

    volatility = row["Volatility"]

    momentum = row["Momentum"]

    drawdown = row["Drawdown"]


    if returns > 0 and momentum > 0 and volatility < 0.008:

        return "Bullish Low-Volatility Regime"


    elif returns > 0 and volatility > 0.01:

        return "High-Volatility Expansion"


    elif returns < 0 and drawdown < -0.10:

        return "Bearish Stress Regime"


    elif momentum < 0:

        return "Weak / Transitional Regime"


    else:

        return "Neutral Market Regime"



