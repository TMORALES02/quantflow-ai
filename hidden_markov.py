import numpy as np
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from sklearn.preprocessing import StandardScaler

from hmmlearn.hmm import GaussianHMM

@st.cache_resource
def entrenar_hmm(data, n_states=4):

    model = GaussianHMM(

        n_components=n_states,

        covariance_type="full",

        n_iter=2000,

        min_covar=0.01,

        random_state=42
    )

    X = data[[

        "Returns",
        "Volatility",
        "Momentum",

    ]].values

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    model.fit(X_scaled)

    hidden_states = model.predict(X_scaled)

    return model, hidden_states, scaler

def ordenar_estados(data, hidden_states):

    state_stats = []

    for state in np.unique(hidden_states):

        mean_return = data.loc[
            hidden_states == state,
            "Returns"
        ].mean()

        state_stats.append(
            (state, mean_return)
        )

    sorted_states = sorted(
        state_stats,
        key=lambda x: x[1]
    )

    labels = [

    "Strong Bearish",

    "Bearish",

    "Bullish",

    "Strong Bullish"
    ]

    state_mapping = {}

    for i, (old_state, _) in enumerate(sorted_states):

        state_mapping[old_state] = labels[i]

    return state_mapping

def agregar_hidden_states(data, hidden_states, state_mapping):

    semantic_states = [
        state_mapping[state]
        for state in hidden_states
    ]

    data["Hidden_State"] = semantic_states

    return data


def crear_grafico_hmm(data, ticker):

    fig = go.Figure()

    color_map = {

    "Strong Bearish": "darkred",

    "Bearish": "red",

    "Neutral": "gray",

    "Bullish": "lime",

    "Strong Bullish": "cyan"
    }

    for state in data["Hidden_State"].unique():

        state_data = data[data["Hidden_State"] == state]

        fig.add_trace(

            go.Scatter(

                x=state_data.index,

                y=state_data["Close"],

                mode="markers",

                name=state,

                marker=dict(
                    size=7,
                    color=color_map[state]
                )
            )
        )

    fig.update_layout(

        template="plotly_dark",

        title={
            "text": f"{ticker} Hidden Market States",
            "x": 0.5
        },

        xaxis_title="Date",

        yaxis_title="Price",

        hovermode="x unified",

        height=700
    )

    return fig


def obtener_forecast_regimen(model, hidden_states, state_mapping):

    current_state = hidden_states[-1]

    transition_probs = model.transmat_[current_state]

    transition_distribution = {}

    for numeric_state, semantic_state in state_mapping.items():

        transition_distribution[semantic_state] = round(
            transition_probs[numeric_state] * 100,
            2
        )

    most_likely_next = np.argmax(
        transition_probs
    )

    forecast = {

    "current_state": state_mapping[current_state],

    "next_state": state_mapping[most_likely_next],

    "probability": round(
        transition_probs[most_likely_next] * 100,
        2
    ),

    "transition_distribution":
        transition_distribution
    }

    return forecast

def mostrar_forecast_regimen(forecast):

    st.subheader(
        "Probabilistic Regime Forecast"
    )

    st.metric(
        "Current State",
        forecast["current_state"]
    )

    st.metric(
        "Most Likely Next State",
        forecast["next_state"]
    )

    st.metric(
        "Transition Probability",
        forecast["probability"]
    )

    st.subheader(
    "Next Regime Probability Distribution"
    )

    st.dataframe(
        forecast["transition_distribution"]
    )

def calcular_confianza_estado(model, data, scaler, state_mapping):

    X = data[[

        "Returns",
        "Volatility",
        "Momentum"

    ]].values

    X_scaled = scaler.transform(X)

    _, probabilities = model.score_samples(X_scaled)

    latest_probs = (

    pd.DataFrame(probabilities)

    .rolling(window=20)

    .mean()

    .iloc[-1]

    .values
)

    probability_dict = {}

    for numeric_state, semantic_state in state_mapping.items():

        probability_dict[semantic_state] = round(
            latest_probs[numeric_state] * 100,
            2
        )

    current_state = max(
        probability_dict,
        key=probability_dict.get
    )

    confidence = probability_dict[current_state]

    return {

        "current_state": current_state,

        "confidence": confidence,

        "all_probabilities": probability_dict
    }

def mostrar_confianza_estado(confidence_data):

    st.subheader(
        "Current Regime Confidence"
    )

    st.metric(
        "Detected Regime",
        confidence_data["current_state"]
    )

    st.metric(
        "Confidence",
        f"{confidence_data['confidence']}%"
    )

    st.subheader(
        "Regime Probability Distribution"
    )

    st.dataframe(
        confidence_data["all_probabilities"]
    )

def calcular_probabilidades_regimen(model, data, scaler, state_mapping):

    X = data[[

        "Returns",
        "Volatility",
        "Momentum"

    ]].values

    X_scaled = scaler.transform(X)

    _, probabilities = model.score_samples(X_scaled)

    probability_df = pd.DataFrame()

    for numeric_state, semantic_state in state_mapping.items():

        probability_df[semantic_state] = (
            probabilities[:, numeric_state] * 100
        )

    probability_df.index = data.index

    probability_df = (
        probability_df
        .ewm(span=30)
        .mean()
    )

    probability_df = probability_df.clip(
    lower=2,
    upper=98
    )
    
    probability_df = probability_df.tail(252)

    return probability_df

def crear_grafico_probabilidades(probability_df, ticker):

    fig = go.Figure()

    for column in probability_df.columns:

        fig.add_trace(

            go.Scatter(

                x=probability_df.index,

                y=probability_df[column],

                mode="lines",

                name=column
            )
        )

    fig.update_layout(

        template="plotly_dark",

        title={
            "text":
            f"{ticker} Regime Probability Evolution",
            "x": 0.5
        },

        xaxis_title="Date",

        yaxis_title="Probability (%)",

        hovermode="x unified",

        height=600
    )

    return fig
