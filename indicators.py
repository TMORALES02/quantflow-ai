import pandas as pd
import numpy as np

#Cambio porcentual diario
def calcular_retornos(data):

    data["Returns"] = data["Close"].pct_change()

    return data

#Desvío estándar rolling
def calcular_volatilidad(data, ventana=20):

    data["Volatility"] = (
        data["Returns"]
        .rolling(window=ventana)
        .std()
    )

    return data

#Tendencia de corto y mediano plazo
def calcular_moving_averages(data):

    data["MA20"] = data["Close"].rolling(window=20).mean()

    data["MA50"] = data["Close"].rolling(window=50).mean()

    return data

#Fuerza direccional del precio
def calcular_momentum(data, ventana=20):

    returns_mean = (
        data["Returns"]
        .rolling(window=ventana)
        .mean()
    )

    returns_std = (
        data["Returns"]
        .rolling(window=ventana)
        .std()
    )

    data["Momentum"] = (
        returns_mean / returns_std
    )

    return data
#Detecta: desviaciones extremas | sobrecompra/sobreventa estadística
def calcular_zscore(data, ventana=20):

    rolling_mean = data["Close"].rolling(window=ventana).mean()

    rolling_std = data["Close"].rolling(window=ventana).std()

    data["ZScore"] = (
        (data["Close"] - rolling_mean)
        / rolling_std
    )

    return data

#Caídas desde máximos históricos
def calcular_drawdown(data):

    cumulative_max = data["Close"].cummax()

    data["Drawdown"] = (
        (data["Close"] - cumulative_max)
        / cumulative_max
    )

    return data