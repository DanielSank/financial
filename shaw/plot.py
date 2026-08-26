from typing import Iterable
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats


def plot(
        pdf_adversary,
        v: float,
        Ns: Iterable[float],
        bs: np.ndarray,
        colors: Iterable[str],
) -> None:
    """
    pdf_adversary: PDF of adversay's bids, from scipy.stats.
    v: Our estimated value of the product
    Ns: Number of adversaries.
    bs: Bids, i.e. x-axis of plots.
    colors: Colors for each curve, one curve for each value in Ns.
    """
    _, ax = plt.subplots()
    for N, color in zip(Ns, colors):
        ax.plot(
                bs,
                (v - bs) * N * pdf_adversary.pdf(bs),
                linewidth=2,
                label=f"Left side: N = {N}",
                color=color,
        )
    ax.plot(
            bs,
            pdf_adversary.cdf(bs),
            linewidth=2,
            label="Right side (CDF)",
            color="black",
    )
    ax.grid()
    ax.legend()
    ax.set_xlabel("Bid")


def figure_1() -> None:
    """
    To make figure_1_combined_vertical for the text, get the plot from
    this function and manually compose it with a zoom-in on the interesting
    bit where the curves cross.
    """
    fig, ax = plt.subplots()
    plot(
            pdf_adversary=stats.Normal(mu=10, loc=2),
            v=10,
            Ns=[10, 20],
            bs=np.linspace(0, 20),
            colors=("tab:blue", "tab:orange", "tab:red", "tab:purple"),
    )


def figure_3() -> None:
    fig, ax = plt.subplots()
    plot(
            pdf_adversary=stats.Mixture(
                components=[
                    stats.Normal(mu=10, sigma=2),
                    stats.Normal(mu=20, sigma=2),
                ],
                weights=[0.5, 0.5],
            ),
            v=18,
            Ns=[15, 17, 20, 23, 25],
            bs=np.linspace(0, 30, 1001),
            colors=("tab:blue", "tab:green", "tab:orange", "tab:red", "tab:purple"),
    )
