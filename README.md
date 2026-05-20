# QuantFlow AI

QuantFlow AI is a quantitative market regime detection system built with Python, Hidden Markov Models (HMM), and Streamlit.

The project analyzes market behavior using probabilistic regime classification and generates:

* Regime probability evolution
* Current regime confidence
* Probabilistic regime forecasts
* Volatility and momentum analytics
* Market state transition probabilities

The goal of the project is to build an institutional-style quantitative analysis framework capable of identifying bullish, bearish, neutral, and high-volatility market environments.

---

# Features

## Hidden Markov Model Regime Detection

The system uses Gaussian Hidden Markov Models to classify market regimes based on:

* Returns
* Volatility
* Momentum

## Probabilistic Regime Forecasting

Instead of using only hard state predictions, the system leverages:

```python
model.predict_proba()
```

This allows:

* smoother regime transitions
* confidence estimation
* probability distributions
* entropy analysis

## Interactive Streamlit Dashboard

The dashboard includes:

* Current regime confidence
* Regime probability distribution
* Regime evolution charts
* Quantitative metrics
* Probabilistic next-regime forecasts

## Advanced Visualization

The probability evolution charts include:

* exponential smoothing
* probability clipping
* rolling probabilistic analysis
* dark institutional-style theme

---

# Project Structure

```text
quantflow-ai/
│
├── app.py
├── hidden_markov.py
├── indicators.py
├── market_data.py
├── metrics.py
├── charts.py
├── probabilistic_analysis.py
├── probabilistic_entropy.py
├── regime_shift.py
├── state_persistence.py
├── state_interpretation.py
├── ai_summary.py
├── ai_interpretation.py
├── analyzer.py
├── openai_analysis.py
├── dynamic_entropy.py
├── requirements.txt
└── README.md
```

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/quantflow-ai.git

cd quantflow-ai
```

---

## 2. Create virtual environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

```bash
streamlit run app.py
```

---

# Technologies Used

* Python
* Streamlit
* Plotly
* Pandas
* NumPy
* Scikit-learn
* hmmlearn
* yfinance

---

# Quantitative Methodology

The model pipeline follows these steps:

1. Download historical market data
2. Calculate quantitative features
3. Standardize feature matrix
4. Train Hidden Markov Model
5. Generate probabilistic regime distributions
6. Smooth probability evolution
7. Forecast future regime transitions

---

# Current Features Used by HMM

```python
X = data[[
    "Returns",
    "Volatility",
    "Momentum"
]].values
```

---

# Example Regimes

The model can identify regimes such as:

* Strong Bullish
* Bullish
* Neutral
* Bearish
* Strong Bearish

depending on:

* market volatility
* return structure
* momentum persistence

---

# Future Improvements

Planned improvements include:

* macroeconomic indicators
* VIX integration
* multi-asset regime analysis
* portfolio optimization
* risk-adjusted allocation engine
* reinforcement learning overlays
* transformer-based market embeddings

---

# Educational Disclaimer

This project is for educational and research purposes only.

It does not constitute financial advice.

---

# Author

Developed by Tomas.

---

# requirements.txt

```text
streamlit
pandas
numpy
plotly
scikit-learn
hmmlearn
yfinance
scipy
openai
python-dotenv
```
