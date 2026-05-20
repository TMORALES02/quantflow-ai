import pandas as pd
import streamlit as st



def detectar_cambios_regimen(data):

    data = data.copy()

    data["Regime_Shift"] = (

        data["Hidden_State"]

        !=

        data["Hidden_State"].shift(1)

    )

    shifts = data[data["Regime_Shift"]]

    return shifts

def mostrar_cambios_regimen(shifts):

    st.subheader(
        "Detected Regime Shifts"
    )

    st.dataframe(

        shifts[[

            "Close",
            "Returns",
            "Volatility",
            "Hidden_State"

        ]]

    )












