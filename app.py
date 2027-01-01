
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from options_lab import (
    bs_price_and_vega,
    mc_compare,
    implied_vol_call
)

st.set_page_config(
    page_title="Options Research Laboratory",
    page_icon="📈",
    layout="wide"
)

st.title("Options Pricing & Quantitative Research Laboratory")
st.markdown("""
Welcome to the **Options Pricing & Quantitative Research Laboratory**.

This interactive project explores how financial derivatives are valued
using mathematical models and computational techniques.

Explore European option pricing, simulate possible market outcomes,
estimate implied volatility, and study volatility patterns.

Use the controls to experiment with different market assumptions and
observe how they influence option values and risk measures.
""")

st.info("Tip: Change the input parameters in the sidebar to experiment with different market scenarios.")
st.caption("An interactive laboratory for European derivatives pricing")

st.sidebar.header("Option Parameters")

S0 = st.sidebar.number_input("Spot Price (S0)", min_value=1.0, value=100.0)
K = st.sidebar.number_input("Strike Price (K)", min_value=1.0, value=100.0)
r = st.sidebar.number_input("Risk-free Rate", min_value=0.0, max_value=1.0, value=0.05, step=0.01)
sigma = st.sidebar.slider("Volatility", 0.05, 1.0, 0.20)
T = st.sidebar.slider("Time to Expiry (years)", 0.1, 5.0, 1.0)

st.subheader("Black–Scholes Valuation")
st.markdown("""
The **Black–Scholes Model** estimates the theoretical value of European
call and put options using mathematical assumptions about the market.

Try changing the parameters in the sidebar to see how the option's
value responds to changes in stock price, volatility, interest rates,
and time to expiry.

**What to observe:** Higher volatility generally increases the value
of both call and put options because greater price uncertainty creates
more potential upside for the option holder.
""")

call_price, call_vega = bs_price_and_vega(S0, K, r, sigma, T, "call")
put_price, _ = bs_price_and_vega(S0, K, r, sigma, T, "put")

c1, c2, c3 = st.columns(3)
c1.metric("European Call Price", f"{call_price:.4f}")
c2.metric("European Put Price", f"{put_price:.4f}")
c3.metric("Call Vega", f"{call_vega:.4f}")
st.info("""
**Understanding the results**

- **Call Price:** The theoretical value of the right to buy the asset.
- **Put Price:** The theoretical value of the right to sell the asset.
- **Vega:** Measures how sensitive the call option price is to changes
  in volatility. A Vega of 10 means approximately a 0.10 increase in
  option value for a one-percentage-point rise in volatility.
""")

st.divider()

st.subheader("Monte Carlo Simulation")
st.markdown("""
Monte Carlo simulation estimates an option's value by generating
many possible future stock-price outcomes.

Instead of relying only on a mathematical formula, it uses
random simulations to approximate the expected payoff of an option.

**Why does this matter?**

- More simulation paths generally produce more stable estimates.
- Randomness means results can vary between simulation runs.
- Antithetic Variates use paired simulations to reduce estimation
  variance and improve computational efficiency.

In this experiment, compare standard Monte Carlo with the
antithetic variance reduction technique.
""")

paths = st.selectbox(
    "Number of simulation paths",
    [1000, 4000, 16000, 64000, 200000],
    index=2
)

if st.button("Run Monte Carlo Simulation"):
    result = mc_compare(S0, K, r, sigma, T, paths)

    st.write("### Simulation Results")

st.write("""
The results below compare two approaches to estimating the
European call option price.
""")

st.json(result)

st.caption("""
**How to interpret the results:** Compare the estimated prices
and standard errors. A lower standard error indicates a more
precise Monte Carlo estimate for the same simulation setup.
""")

st.divider()

st.subheader("Implied Volatility Calculator")
st.markdown("""
**Implied Volatility (IV)** is the volatility level implied by an
option's observed market price.

Unlike historical volatility, which looks at past price movements,
implied volatility is derived from the current option price using
an option pricing model.

**Why is it useful?**

- It helps quantify the market's expectations of future price fluctuations.
- It allows us to compare volatility expectations across options.
- It is an important input in quantitative option pricing and risk analysis.

Enter an observed call option price below to estimate the volatility
that makes the Black–Scholes model match that price.
""")
market_price = st.number_input(
    "Observed Call Option Price",
    min_value=0.01,
    value=float(call_price),
    key="market_price"
)
if st.button("Calculate Implied Volatility"):
    iv = implied_vol_call(market_price, S0, K, r, T)
    st.success(f"Implied Volatility: {iv:.6f} ({iv*100:.2f}%)")

st.divider()

st.subheader("Research Visualizations")

st.image("options_lab.png", use_container_width=True)

st.caption(
    "Educational model using synthetic research data. "
    "Not a live trading system or investment recommendation."
)

