import streamlit as st


def construir_contexto_mercado(forecast, confidence_data, entropy, state_summary):

    current_state = forecast["current_state"]

    current_description = (

        state_summary.loc[

            current_state,

            "Description"

        ]
    )
    entropy_description = interpretar_entropia(entropy)

    risk_level = calcular_riesgo_mercado(entropy, confidence_data["confidence"])

    context = f"""

    Current Hidden State:
    State {current_state}

    Regime Description:
    {current_description}

    Forecasted Next State:
    State {forecast['next_state']}

    Transition Probability:
    {forecast['probability']}%

    Model Confidence:
    {confidence_data['confidence']}%

    Market Entropy:
    {entropy:.4f}

    Entropy Interpretation:
    {entropy_description}

    Market Risk Level:
    {risk_level}

    """.strip()

    return context


def mostrar_contexto_mercado(context):

    st.subheader(
        "AI Market Context"
    )

    st.code(context)

def interpretar_entropia(entropy):

    if entropy < 0.8:

        return (
            "Low entropy: the market appears "
            "stable and highly persistent."
        )

    elif entropy < 1.5:

        return (
            "Moderate entropy: the market shows "
            "mixed behavior with some uncertainty."
        )

    else:

        return (
            "High entropy: the market appears "
            "unstable with elevated regime uncertainty."
        )

def calcular_riesgo_mercado(entropy, confidence):

    if entropy > 1.5 and confidence < 70:

        return "HIGH RISK"

    elif entropy > 1.0:

        return "MODERATE RISK"

    else:

        return "LOW RISK"


