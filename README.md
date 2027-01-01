# Options Pricing & Quantitative Research Laboratory

An educational quantitative-finance project implementing European option pricing,
Monte Carlo valuation, variance reduction, and implied-volatility recovery.

## Research questions

1. How does the Black–Scholes model calculate a European call and put price?
2. How does Monte Carlo estimate the discounted expected option payoff?
3. How does the standard error behave as the number of paths increases?
4. Can antithetic variates reduce estimator variance under an equal total path budget?
5. Can implied volatility be recovered from a theoretical option price?

## Features

- Standard normal PDF and CDF implemented with Python's `math` module.
- Black–Scholes European call/put pricing and analytical Vega.
- Put–call parity validation.
- Risk-neutral Monte Carlo simulation.
- Antithetic variates with the same total simulated terminal-price budget.
- Newton–Raphson implied-volatility solver with bracketed bisection fallback.
- Two-panel chart: Monte Carlo standard error convergence and synthetic volatility smile/skew.

## Baseline

| Parameter | Value |
|---|---:|
| Spot price (`S0`) | 100.0 |
| At-the-money strike (`K`) | 100.0 |
| Risk-free rate (`r`) | 0.05 |
| Volatility (`sigma`) | 0.20 |
| Time (`T`) | 1.0 year |
| Path budgets | 1,000; 4,000; 16,000; 64,000; 200,000 |

## Run in Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Choose **File → Upload notebook** and upload `options_lab.ipynb` from this repository.
3. Run the notebook cells from top to bottom.

Alternatively, upload `options_lab.py` to Colab and run:
```python
!python options_lab.py
```

## Run locally

```bash
pip install -r requirements.txt
python options_lab.py
```

## Model assumptions and limitations

This is an educational model, not a trading system or investment recommendation.
The Black–Scholes implementation assumes European exercise, no dividends, constant
risk-free rate and volatility, frictionless markets, and lognormal stock prices.
The Monte Carlo estimator uses risk-neutral geometric Brownian motion and discounts
payoffs at the risk-free rate.

The volatility smile/skew is deliberately synthetic: market volatility is generated
from a quadratic function of strike, then recovered from Black–Scholes prices. It
illustrates the mechanics of implied-volatility inversion; it is not live market data.

For an exact equal-budget comparison, the path count must be even. The antithetic
standard error is calculated across the `N/2` pair averages, not across the individual
`N` payoffs.

## Repository structure

- `options_lab.py` — complete implementation.
- `options_lab.ipynb` — walkthrough notebook.
- `docs/mathematical_foundations.md` — formulas and intuition.
- `docs/methodology.md` — numerical methods and validation.
- `results/options_lab.png` — generated output chart (after running the script).

## Author

Add your name, institution, and project date here before publishing.
