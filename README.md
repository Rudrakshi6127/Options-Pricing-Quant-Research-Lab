
# Options Pricing & Quantitative Research Laboratory

<p align="center">

  **An Interactive Quantitative Finance Research Project**

  🚀 **[LAUNCH LIVE APPLICATION](https://options-pricing-quant-lab.streamlit.app/)**

</p>

An educational quantitative finance project exploring European derivatives valuation through analytical pricing models, Monte Carlo simulation, variance reduction, and implied volatility estimation.

---

## Project Overview

The Options Pricing & Quantitative Research Laboratory is an interactive Python-based research application designed to demonstrate the mathematical and computational techniques used in quantitative finance.

The project combines analytical option pricing with numerical simulation methods to explore how financial assumptions influence derivative valuations.

Users can experiment with market parameters, compare pricing approaches, estimate implied volatility, and examine volatility patterns through interactive visualizations.

## Interactive Application

**[Open the Live Streamlit Application](https://options-pricing-quant-lab.streamlit.app/)**

The application provides four main research experiences:

- **Black–Scholes Valuation:** Calculate European call and put prices and examine analytical Vega.
- **Monte Carlo Simulation:** Estimate option prices using simulated future stock-price outcomes.
- **Implied Volatility Calculator:** Recover implied volatility from an observed call option price.
- **Research Visualizations:** Explore Monte Carlo convergence and synthetic volatility smile/skew patterns.

Users can adjust the input parameters and observe how the model outputs respond.

---

## Research Questions

1. How does the Black–Scholes model calculate European call and put prices?
2. How does Monte Carlo simulation estimate the discounted expected option payoff?
3. How does standard error behave as the number of simulation paths increases?
4. Can antithetic variates reduce estimator variance under an equal total path budget?
5. Can implied volatility be recovered from a theoretical option price?

---

## Key Features

- Standard normal PDF and CDF implemented using Python's `math` module.
- Black–Scholes European call and put pricing.
- Analytical Vega calculation.
- Put–call parity validation.
- Risk-neutral Monte Carlo simulation.
- Antithetic variates for variance reduction.
- Equal-total-path-budget comparison.
- Newton–Raphson implied volatility solver with bracketed bisection fallback.
- Monte Carlo standard error convergence visualization.
- Synthetic volatility smile and skew visualization.
- Interactive Streamlit application.

---

## Mathematical Foundations

### 1. Black–Scholes Option Pricing

The Black–Scholes model estimates the theoretical value of European options under specified market assumptions.

The European call price is:

C = S₀N(d₁) − Ke⁻ʳᵀN(d₂)

The European put price is:

P = Ke⁻ʳᵀN(−d₂) − S₀N(−d₁)

Where:

- S₀ = Current underlying asset price
- K = Strike price
- r = Risk-free interest rate
- T = Time to maturity
- σ = Annualised volatility
- N(x) = Standard normal cumulative distribution function

### 2. Analytical Vega

Vega measures the sensitivity of an option's theoretical price to changes in volatility.

It helps quantify how uncertainty in the underlying asset affects option valuation.

### 3. Monte Carlo Simulation

Monte Carlo valuation estimates the expected discounted payoff by simulating possible future asset prices under risk-neutral geometric Brownian motion.

The estimated option value is obtained from the average discounted payoff across simulated paths.

### 4. Antithetic Variance Reduction

Antithetic variates pair random outcomes with their corresponding negative outcomes.

The technique aims to reduce estimator variance and improve the precision of Monte Carlo estimates.

### 5. Implied Volatility

Implied volatility is recovered by finding the volatility input that makes the Black–Scholes theoretical call price match an observed option price.

The implementation uses Newton–Raphson iteration with a bracketed bisection fallback.

---

## Baseline Parameters

The following inputs are used for the baseline research experiment.

| Parameter | Value |
|---|---:|
| Spot Price (S₀) | 100.0 |
| At-the-money Strike (K) | 100.0 |
| Risk-free Rate (r) | 0.05 |
| Volatility (σ) | 0.20 |
| Time to Maturity (T) | 1 year |
| Simulation Path Budgets | 1,000; 4,000; 16,000; 64,000; 200,000 |

For these baseline inputs, the theoretical Black–Scholes European call price is approximately 10.4506.

The implied volatility recovery experiment should return approximately 20% when supplied with this theoretical call price.

---

## Research Visualizations

The project includes a two-panel research visualization:

**Monte Carlo Convergence**

Illustrates how the standard error of Monte Carlo estimates changes as the number of simulation paths increases.

**Volatility Smile and Skew**

Demonstrates how implied volatility can vary across option strike prices using synthetic educational data.

The volatility smile/skew visualization is illustrative and does not use live market data.

---

## Technologies Used

| Technology | Application |
|---|---|
| Python | Core implementation |
| NumPy | Numerical computation |
| Matplotlib | Research visualization |
| Streamlit | Interactive web application |
| Google Colab | Notebook development |
| GitHub | Version control and project hosting |

---

## Repository Structure

```text
Options-Pricing-Quant-Research-Lab/
│
├── README.md
├── UPLOAD_CHECKLIST.md
├── app.py
├── options_lab.py
├── options_lab.ipynb
├── options_lab.png
└── requirements.txt
```

---

## Getting Started

### Option 1: Use the Interactive Application

No local installation is required.

Simply open:

**[Options Pricing & Quantitative Research Laboratory](https://options-pricing-quant-lab.streamlit.app/)**

Adjust the sidebar parameters and explore the available research tools.

### Option 2: Run Using Google Colab

1. Open Google Colab.
2. Download `options_lab.ipynb` from this repository.
3. Upload the notebook to Colab.
4. Execute the notebook cells sequentially.

Alternatively, upload `options_lab.py` and execute:

```python
!python options_lab.py
```

### Option 3: Run Locally

Clone the repository:

```bash
git clone https://github.com/Rudrakshi6127/Options-Pricing-Quant-Research-Lab.git
```

Navigate into the project:

```bash
cd Options-Pricing-Quant-Research-Lab
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the research script:

```bash
python options_lab.py
```

Launch the interactive application:

```bash
streamlit run app.py
```

---

## Model Assumptions and Limitations

This project is intended for educational and quantitative research purposes.

The Black–Scholes implementation assumes:

- European-style option exercise.
- No dividends.
- Constant risk-free interest rate.
- Constant volatility.
- Frictionless markets.
- Lognormally distributed underlying asset prices.

The Monte Carlo estimator uses risk-neutral geometric Brownian motion and discounts simulated payoffs at the risk-free rate.

The volatility smile/skew is deliberately synthetic. Market volatility is generated using a quadratic function of strike and recovered through Black–Scholes pricing.

It is not a representation of live market conditions.

For an exact equal-budget comparison, the simulation path count must be even. The antithetic standard error is calculated across the N/2 pair averages rather than individual payoffs.

---

## Project Objectives and Learning Outcomes

This project demonstrates the practical application of:

- Mathematical modelling in financial derivatives.
- Numerical methods and computational finance.
- Stochastic simulation.
- Variance reduction techniques.
- Root-finding algorithms.
- Financial risk sensitivity analysis.
- Interactive quantitative research visualization.

---

## Author

**Rudrakshi Patel**

B.Tech – Computer Engineering

NMIMS MPSTME, Mumbai

**Project:** Options Pricing & Quantitative Research Laboratory

**Year:** 2027

---

## Disclaimer

This project is developed exclusively for educational and quantitative research purposes.

It does not provide financial advice, live trading signals, or investment recommendations.
