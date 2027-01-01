
import streamlit as st

from options_lab import (
    bs_price_and_vega,
    mc_compare,
    implied_vol_call
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Options Research Laboratory",
    page_icon="📈",
    layout="wide"
)

# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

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

st.info(
    "Getting started: Adjust the market parameters in the sidebar "
    "and explore how each change affects the results."
)

st.caption("An interactive laboratory for European derivatives pricing")

# --------------------------------------------------
# INPUT PARAMETERS
# --------------------------------------------------

st.sidebar.header("Option Parameters")

S0 = st.sidebar.number_input(
    "Spot Price (S0)", min_value=1.0, value=100.0
)

K = st.sidebar.number_input(
    "Strike Price (K)", min_value=1.0, value=100.0
)

r = st.sidebar.number_input(
    "Risk-free Rate",
    min_value=0.0,
    max_value=1.0,
    value=0.05,
    step=0.01
)

sigma = st.sidebar.slider(
    "Volatility", 0.05, 1.0, 0.20
)

T = st.sidebar.slider(
    "Time to Expiry (years)", 0.1, 5.0, 1.0
)

st.sidebar.divider()

st.sidebar.caption("""
**Parameter guide**

- Spot Price: Current underlying asset price.
- Strike Price: Contract exercise price.
- Risk-free Rate: Assumed annual risk-free interest rate.
- Volatility: Annualised price variability.
- Time to Expiry: Remaining contract duration in years.
""")

# --------------------------------------------------
# BLACK-SCHOLES VALUATION
# --------------------------------------------------

st.subheader("1. Black–Scholes Valuation")

st.markdown("""
The **Black–Scholes Model** estimates the theoretical value of
European call and put options using mathematical assumptions
about the market.

Experiment with the sidebar inputs to see how changes in stock
price, volatility, interest rates, and expiry affect option values.

**What to observe:** Higher volatility generally increases the
theoretical value of both call and put options.
""")

call_price, call_vega = bs_price_and_vega(
    S0, K, r, sigma, T, "call"
)

put_price, _ = bs_price_and_vega(
    S0, K, r, sigma, T, "put"
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "European Call Price",
    f"{call_price:.4f}"
)

c2.metric(
    "European Put Price",
    f"{put_price:.4f}"
)

c3.metric(
    "Call Vega",
    f"{call_vega:.4f}"
)

st.info("""
**Understanding the results**

- **Call Price:** The theoretical value of the right to buy the asset.
- **Put Price:** The theoretical value of the right to sell the asset.
- **Vega:** Measures how sensitive an option's price is to volatility.

For example, if Vega is 10, a one-percentage-point increase
in volatility corresponds to an approximate 0.10 increase
in the option price.
""")

st.divider()

# --------------------------------------------------
# MONTE CARLO SIMULATION
# --------------------------------------------------

st.subheader("2. Monte Carlo Simulation")

st.markdown("""
Monte Carlo simulation estimates an option's value by generating
many possible future stock-price outcomes.

Instead of relying only on a mathematical formula, it uses
random simulations to approximate the expected option payoff.

**Why is this useful?**

- More simulation paths generally produce more stable estimates.
- Randomness means results can vary between simulation runs.
- Antithetic Variates use paired simulations to reduce estimation
  variance.

This experiment compares standard Monte Carlo with an
antithetic variance reduction technique.
""")

paths = st.selectbox(
    "Number of simulation paths",
    [1000, 4000, 16000, 64000, 200000],
    index=2
)

if st.button("Run Monte Carlo Simulation", type="primary"):

    with st.spinner("Running simulations..."):

        try:
            result = mc_compare(
                S0, K, r, sigma, T, paths
            )

            st.success("Simulation completed successfully!")

            st.markdown("### Simulation Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "Standard MC Price",
                f"{result['plain_price']:.4f}"
            )

            col2.metric(
                "Antithetic MC Price",
                f"{result['antithetic_price']:.4f}"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Standard MC Error",
                f"{result['plain_se']:.6f}"
            )

            col4.metric(
                "Antithetic MC Error",
                f"{result['antithetic_se']:.6f}"
            )

            st.caption(
                f"Simulation paths: {paths:,}"
            )

            st.info("""
            **How to interpret the results**

            Compare the two estimated prices and their standard errors.

            A lower standard error indicates a more precise estimate
            for the simulation performed.

            Antithetic Variates aim to reduce simulation variance
            by using negatively correlated paired random outcomes.
            """)

            with st.expander("View detailed simulation output"):
                st.json(result)

        except Exception as e:
            st.error(f"Simulation error: {e}")

st.divider()

# --------------------------------------------------
# IMPLIED VOLATILITY
# --------------------------------------------------

st.subheader("3. Implied Volatility Calculator")

st.markdown("""
**Implied Volatility (IV)** is the volatility level implied by
an option's observed market price.

Unlike historical volatility, which looks at past price movements,
implied volatility is derived from an option's current price
using an option pricing model.

**Why is it useful?**

- It helps quantify market expectations of future price fluctuations.
- It allows volatility expectations to be compared across options.
- It is an important input in quantitative option pricing and risk analysis.

Enter an observed call option price to estimate the volatility
that makes the Black–Scholes model match that price.
""")

st.caption(
    "The default observed price is the theoretical call price "
    "calculated from your current sidebar parameters."
)

market_price = st.number_input(
    "Observed Call Option Price",
    min_value=0.01,
    value=float(call_price),
    key="market_price"
)

if st.button("Calculate Implied Volatility"):

    try:

        iv = implied_vol_call(
            market_price, S0, K, r, T
        )

        st.success(
            f"Implied Volatility: {iv:.6f} ({iv*100:.2f}%)"
        )

        st.info(
            f"The observed option price implies an annualised "
            f"volatility of {iv*100:.2f}% under the Black–Scholes model."
        )

    except ValueError as e:

        st.error(
            f"Unable to calculate implied volatility: {e}"
        )

    except Exception as e:

        st.error(
            f"An unexpected error occurred: {e}"
        )

st.divider()

# --------------------------------------------------
# RESEARCH VISUALIZATIONS
# --------------------------------------------------

st.subheader("4. Research Visualizations")

st.markdown("""
Visualizations help identify patterns that may not be immediately
obvious from numerical outputs.

The research chart below illustrates volatility patterns across
different option strike prices.

**What to observe:**

- A volatility smile represents higher implied volatility
  at certain strike prices away from the centre.
- A volatility skew represents an asymmetric volatility pattern.
- These patterns help illustrate how option prices can reflect
  different volatility expectations across strikes.
""")

st.image(
    "options_lab.png",
    use_container_width=True
)

st.caption("""
The displayed volatility research visualization uses synthetic
educational data. It does not represent live market quotes.
""")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
### About This Project

This laboratory demonstrates the application of computational
methods in quantitative finance, including:

- Black–Scholes analytical option pricing
- Analytical Vega calculation
- Monte Carlo option valuation
- Antithetic variance reduction
- Implied volatility estimation
- Volatility smile and skew visualization

**Disclaimer:** This is an educational research project.
It is not a live trading system or investment recommendation.
""")

st.caption(
    "Options Pricing & Quantitative Research Laboratory | "
    "Educational Quantitative Finance Project"
)
