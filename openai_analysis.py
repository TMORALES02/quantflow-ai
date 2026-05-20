import os

from openai import OpenAI

from dotenv import load_dotenv

import streamlit as st


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

@st.cache_data
def generar_analisis_ai(market_context):

    prompt = f"""

    You are an advanced quantitative market analyst specializing in:

    - probabilistic regime modeling
    - Hidden Markov Models
    - volatility clustering
    - market entropy analysis
    - regime persistence
    - probabilistic forecasting
    - risk interpretation

    Your task is to interpret the following market regime data using a probabilistic and risk-aware framework.

    IMPORTANT RULES:

    - Do NOT provide direct financial advice
    - Do NOT explicitly say "buy", "sell", or "hold"
    - Do NOT predict exact future prices
    - Treat all outputs as probabilistic interpretations
    - Emphasize uncertainty and regime dynamics
    - Focus on:
        - regime stability
        - transition probability
        - volatility conditions
        - entropy and uncertainty
        - persistence strength
        - potential regime shifts
        - favorable or unfavorable market conditions
        - probabilistic risk asymmetry

    When appropriate:
    - explain whether current conditions historically resemble stable or unstable market environments
    - discuss whether risk conditions appear elevated or compressed
    - identify whether the market appears trend-following, transitional, or stressed
    - explain whether current probabilistic conditions appear supportive or unfavorable for risk exposure

    Market Context:

    {market_context}

    write the final answer in spanish
    """

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role": "system",

                "content":
                "You are a quantitative financial analyst."
            },

            {
                "role": "user",

                "content": prompt
            }
        ],

        temperature=0.3
    )

    analysis = response.choices[0].message.content

    return analysis

def mostrar_analisis_ai(analysis):

    st.subheader(
        "AI Market Interpretation"
    )

    st.write(analysis)




