import pandas as pd
import streamlit as st

def calcular_persistencia_estados(data):
    
    durations = []

    current_state = None

    duration = 0


    for state in data["Hidden_State"]:

        if state == current_state:

            duration += 1

        else:

            if current_state is not None:

                durations.append({
                    "State": current_state,
                    "Duration": duration
                })

            current_state = state

            duration = 1


    durations.append({
        "State": current_state,
        "Duration": duration
    })


    durations_df = pd.DataFrame(durations)


    summary = (

        durations_df.groupby("State")

        .agg({

            "Duration": [
                "mean",
                "max",
                "count"
            ]

        })

        .round(2)
    )

    summary.columns = [

        "Average Duration",
        "Max Duration",
        "Occurrences"

    ]

    return summary

def mostrar_persistencia(summary):

    st.subheader("Hidden State Persistence")

    st.dataframe(summary)
























