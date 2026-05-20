import streamlit as st

from market_data import descargar_datos
from charts import crear_grafico_precio
from probabilistic_analysis import (
    calcular_estadisticas_distribucion,
    mostrar_estadisticas_distribucion,
    crear_grafico_distribucion,
    detectar_regimen_volatilidad,
    mostrar_regimen_volatilidad,
    clasificar_regimenes_historicos,
    crear_grafico_regimenes,
    calcular_matriz_transicion,
    mostrar_matriz_transicion,
    crear_heatmap_transiciones,
    calcular_duracion_regimenes,
    mostrar_duracion_regimenes,
    mostrar_entropia
)

from metrics import (
    obtener_metricas,
    mostrar_metricas
)

from indicators import (
    calcular_retornos,
    calcular_volatilidad,
    calcular_moving_averages,
    calcular_momentum,
    calcular_zscore,
    calcular_drawdown
)

from hidden_markov import (
    entrenar_hmm,
    ordenar_estados,
    agregar_hidden_states,
    crear_grafico_hmm,
    obtener_forecast_regimen,
    mostrar_forecast_regimen,
    calcular_confianza_estado,
    mostrar_confianza_estado,
    calcular_probabilidades_regimen,
    crear_grafico_probabilidades
)

from state_interpretation import (
    interpretar_estados,
    mostrar_interpretacion_estados
)

from state_persistence import (
    calcular_persistencia_estados,
    mostrar_persistencia
)

from probabilistic_entropy import (
    calcular_entropia_probabilistica,
    crear_grafico_entropia_probabilistica
)

from regime_shift import (
    detectar_cambios_regimen,
    mostrar_cambios_regimen
)

from ai_interpretation import (
    construir_contexto_mercado,
    mostrar_contexto_mercado
)

from openai_analysis import (
    generar_analisis_ai,
    mostrar_analisis_ai
)

st.title("QuantFlow AI")

ticker = st.text_input("Ticker")

if ticker:

    data = descargar_datos(ticker)

    data = calcular_retornos(data)

    data = calcular_volatilidad(data)

    data = calcular_moving_averages(data)

    data = calcular_momentum(data)

    data = calcular_zscore(data)

    data = calcular_drawdown(data)

    st.subheader("Market Data")

    st.dataframe(data.tail())

    metrics = obtener_metricas(data)    

    mostrar_metricas(metrics)
   
    st.subheader("Price Analysis")

    fig = crear_grafico_precio(data, ticker)

    st.plotly_chart(fig, use_container_width=True)


    data = data.dropna().copy()

    returns = data["Returns"]

    hmm_model, hidden_states, scaler = entrenar_hmm(data)

    state_mapping = ordenar_estados(data, hidden_states)

    data = agregar_hidden_states(data, hidden_states, state_mapping)


    distribution_stats = calcular_estadisticas_distribucion(returns)
    
    mostrar_estadisticas_distribucion(distribution_stats)

    distribution_fig = crear_grafico_distribucion(returns, ticker)

    st.plotly_chart(distribution_fig,use_container_width=True)

    regime_data = detectar_regimen_volatilidad(data)

    mostrar_regimen_volatilidad(regime_data)

    data = clasificar_regimenes_historicos(data)

    regime_fig = crear_grafico_regimenes(data, ticker)

    st.plotly_chart(
        regime_fig,
        use_container_width=True
    )

    transition_matrix = calcular_matriz_transicion(data)

    mostrar_matriz_transicion(transition_matrix)

    heatmap_fig = crear_heatmap_transiciones(transition_matrix)

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )

    avg_durations = calcular_duracion_regimenes(data)
    
    mostrar_duracion_regimenes(avg_durations)

    st.subheader("Hidden Markov Market States")

    hmm_fig = crear_grafico_hmm(data, ticker)

    st.plotly_chart(
        hmm_fig,
        use_container_width=True
    )

    state_summary = interpretar_estados(data)

    mostrar_interpretacion_estados(state_summary)

    forecast = obtener_forecast_regimen(hmm_model, hidden_states, state_mapping)

    mostrar_forecast_regimen(forecast)

    persistence_summary = calcular_persistencia_estados(data)

    mostrar_persistencia(persistence_summary)

    confidence_data = calcular_confianza_estado(hmm_model, data, scaler, state_mapping)

    probability_df = calcular_probabilidades_regimen(hmm_model, data, scaler, state_mapping)

    mostrar_confianza_estado(confidence_data)

    probability_fig = crear_grafico_probabilidades(probability_df, ticker)

    st.plotly_chart(
        probability_fig,
        use_container_width=True
    )

    prob_entropy = calcular_entropia_probabilistica(hmm_model, data, scaler)

    entropy = prob_entropy.iloc[-1]

    entropy_fig = crear_grafico_entropia_probabilistica(prob_entropy, ticker)

    st.plotly_chart(
        entropy_fig,
        use_container_width=True
    )

    shifts = detectar_cambios_regimen(data)

    mostrar_cambios_regimen(shifts)
    st.write(state_summary)

    market_context = construir_contexto_mercado(forecast, confidence_data, entropy, state_summary)

    mostrar_contexto_mercado(market_context)

    ai_analysis = generar_analisis_ai(market_context)

    mostrar_analisis_ai(ai_analysis)
            