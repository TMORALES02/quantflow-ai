import plotly.graph_objects as go


def crear_grafico_precio(data, ticker):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            name="Close Price",
            line=dict(
                width=3,
                color="cyan"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA20"],
            mode="lines",
            name="MA20",
            line=dict(
                width=2,
                dash="dot",
                color="orange"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA50"],
            mode="lines",
            name="MA50",
            line=dict(
                width=2,
                dash="dash",
                color="magenta"
            )
        )
    )

    fig.update_layout(
        template="plotly_dark",

        title={
            "text": f"{ticker} Market Dynamics",
            "x": 0.5,
            "xanchor": "center"
        },

        xaxis_title="Date",
        yaxis_title="Price",

        hovermode="x unified",

        height=700
    )

    fig.update_xaxes(
        rangeslider_visible=True
    )

    return fig