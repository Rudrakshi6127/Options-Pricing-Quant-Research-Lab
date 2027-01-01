"""
Options Pricing & Quantitative Research Laboratory
Educational implementation of Black-Scholes, Monte Carlo,
antithetic variates, and implied-volatility recovery.

Assumptions: European options, no dividends, constant r and sigma,
frictionless markets, and risk-neutral geometric Brownian motion.
"""

import math
import numpy as np
import matplotlib.pyplot as plt


def norm_pdf(x):
    """Standard normal probability density function."""
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def norm_cdf(x):
    """Standard normal cumulative distribution function."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def bs_price_and_vega(S0, K, r, sigma, T, kind="call"):
    """
    Return Black-Scholes price and Vega for a European option.
    Vega is d(price)/d(sigma), where sigma is in decimal units.
    """
    if S0 <= 0 or K <= 0 or sigma <= 0 or T <= 0:
        raise ValueError("S0, K, sigma and T must be positive.")
    if kind not in ("call", "put"):
        raise ValueError("kind must be 'call' or 'put'.")

    d1 = (math.log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    if kind == "call":
        price = S0 * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)
    else:
        price = K * math.exp(-r * T) * norm_cdf(-d2) - S0 * norm_cdf(-d1)

    vega = S0 * norm_pdf(d1) * math.sqrt(T)
    return price, vega


def mc_compare(S0, K, r, sigma, T, total_paths, seed=42):
    """
    Compare plain Monte Carlo and antithetic Monte Carlo using the
    same total number of simulated terminal prices.

    Antithetic: generate half Z values and pair each Z with -Z.
    Standard error is computed across the half number of pair averages.
    """
    if total_paths < 2:
        raise ValueError("total_paths must be at least 2.")
    if total_paths % 2 != 0:
        raise ValueError("total_paths must be even for an exact equal-budget comparison.")

    rng = np.random.default_rng(seed)
    half = total_paths // 2
    drift = (r - 0.5 * sigma**2) * T
    diffusion = sigma * math.sqrt(T)

    # Plain MC uses exactly total_paths independent standard-normal draws.
    z_plain = rng.standard_normal(total_paths)
    st_plain = S0 * np.exp(drift + diffusion * z_plain)
    payoff_plain = np.maximum(st_plain - K, 0.0)
    discounted_plain = math.exp(-r * T) * payoff_plain
    plain_price = float(np.mean(discounted_plain))
    plain_se = float(np.std(discounted_plain, ddof=1) / math.sqrt(total_paths))

    # Antithetic MC uses half draws, each paired with its negative.
    z_half = rng.standard_normal(half)
    st_plus = S0 * np.exp(drift + diffusion * z_half)
    st_minus = S0 * np.exp(drift - diffusion * z_half)
    payoff_plus = np.maximum(st_plus - K, 0.0)
    payoff_minus = np.maximum(st_minus - K, 0.0)
    pair_averages = math.exp(-r * T) * 0.5 * (payoff_plus + payoff_minus)
    anti_price = float(np.mean(pair_averages))
    anti_se = float(np.std(pair_averages, ddof=1) / math.sqrt(half))

    return {
        "plain_price": plain_price,
        "plain_se": plain_se,
        "antithetic_price": anti_price,
        "antithetic_se": anti_se,
        "half_pairs": half,
        "total_paths": total_paths,
    }


def implied_vol_call(target_price, S0, K, r, T, tol=1e-10, max_iter=100):
    """
    Recover call implied volatility.
    Newton-Raphson is used when Vega is sufficiently large.
    A bracketed bisection fallback protects against unstable Newton steps.
    """
    intrinsic = max(S0 - K * math.exp(-r * T), 0.0)
    upper_bound = S0
    if target_price < intrinsic - tol or target_price >= upper_bound:
        raise ValueError("Target call price is outside valid no-arbitrage bounds.")

    low, high = 1e-8, 5.0
    sigma = 0.20

    for _ in range(max_iter):
        price, vega = bs_price_and_vega(S0, K, r, sigma, T, "call")
        diff = price - target_price

        if abs(diff) < tol:
            return sigma

        # Maintain a valid bracket using monotonicity of call price in volatility.
        if diff > 0:
            high = sigma
        else:
            low = sigma

        if vega > 1e-6:
            candidate = sigma - diff / vega
        else:
            candidate = float("nan")

        # Reject Newton steps outside the bracket or non-finite steps.
        if not math.isfinite(candidate) or candidate <= low or candidate >= high:
            candidate = 0.5 * (low + high)

        sigma = candidate

    # Final check after maximum iterations.
    price, _ = bs_price_and_vega(S0, K, r, sigma, T, "call")
    if abs(price - target_price) < 1e-7:
        return sigma
    raise RuntimeError("Implied volatility did not converge.")


def run_experiments():
    S0, K_atm, r, sigma_true, T = 100.0, 100.0, 0.05, 0.20, 1.0

    call, vega = bs_price_and_vega(S0, K_atm, r, sigma_true, T, "call")
    put, _ = bs_price_and_vega(S0, K_atm, r, sigma_true, T, "put")
    parity_rhs = S0 - K_atm * math.exp(-r * T)

    print("BLACK-SCHOLES BASELINE")
    print(f"Call price: {call:.6f}")
    print(f"Put price:  {put:.6f}")
    print(f"Vega:       {vega:.6f}")
    print(f"Put-call parity LHS (C-P): {call-put:.6f}")
    print(f"Put-call parity RHS:       {parity_rhs:.6f}")
    print(f"Parity absolute error:     {abs((call-put)-parity_rhs):.3e}")

    path_counts = [1_000, 4_000, 16_000, 64_000, 200_000]
    rows = []
    for n in path_counts:
        result = mc_compare(S0, K_atm, r, sigma_true, T, n, seed=42)
        rows.append(result)
        print(
            f"N={n:>7,} | Plain={result['plain_price']:.5f} "
            f"(SE {result['plain_se']:.5f}) | "
            f"Antithetic={result['antithetic_price']:.5f} "
            f"(SE {result['antithetic_se']:.5f})"
        )

    strikes = np.linspace(70.0, 130.0, 9)
    market_vols = 0.20 + 0.0022 * (strikes - 100.0)**2 - 0.0015 * (strikes - 100.0)
    recovered_vols = []
    for strike, market_vol in zip(strikes, market_vols):
        market_call, _ = bs_price_and_vega(S0, float(strike), r, float(market_vol), T, "call")
        recovered = implied_vol_call(market_call, S0, float(strike), r, T)
        recovered_vols.append(recovered)

    max_error = float(np.max(np.abs(market_vols - np.array(recovered_vols))))
    print(f"\nMaximum implied-volatility recovery error: {max_error:.3e}")

    # Two-panel chart: convergence / standard error and volatility smile-skew.
    ns = np.array(path_counts, dtype=float)
    plain_ses = np.array([x["plain_se"] for x in rows])
    anti_ses = np.array([x["antithetic_se"] for x in rows])

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].loglog(ns, plain_ses, "o-", label="Plain Monte Carlo")
    axes[0].loglog(ns, anti_ses, "s-", label="Antithetic Monte Carlo")
    reference = plain_ses[0] * np.sqrt(ns[0] / ns)
    axes[0].loglog(ns, reference, "--", label=r"Reference $N^{-1/2}$")
    axes[0].set_title("Monte Carlo Standard Error")
    axes[0].set_xlabel("Total simulated paths (N)")
    axes[0].set_ylabel("Estimated standard error")
    axes[0].grid(True, which="both", alpha=0.3)
    axes[0].legend()

    axes[1].plot(strikes, market_vols * 100, "o-", label="Input market volatility")
    axes[1].plot(strikes, np.array(recovered_vols) * 100, "x--", label="Recovered implied volatility")
    axes[1].set_title("Synthetic Implied Volatility Smile / Skew")
    axes[1].set_xlabel("Strike price (K)")
    axes[1].set_ylabel("Implied volatility (%)")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend()

    fig.suptitle("Options Pricing & Quantitative Research Laboratory")
    fig.tight_layout()
    output_path = "options_lab.png"
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    print(f"\nSaved chart to: {output_path}")
    plt.show()

    return {
        "call": call,
        "put": put,
        "vega": vega,
        "parity_error": abs((call-put)-parity_rhs),
        "max_iv_error": max_error,
        "path_results": rows,
        "strikes": strikes,
        "market_vols": market_vols,
        "recovered_vols": np.array(recovered_vols),
    }


if __name__ == "__main__":
    results = run_experiments()
