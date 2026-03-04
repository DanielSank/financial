from typing import overload

import dataclasses
import matplotlib.pyplot as plt
import numpy as np


def payment_per_period(
        interest_rate_per_period: float,
        loan_amount: float,
        periods: int,
) -> float:
    numerator = interest_rate_per_period * loan_amount * (1 + interest_rate_per_period)**(periods - 1)
    denominator = (1 + interest_rate_per_period)**(periods - 1) - 1
    return numerator / denominator


@overload
def remaining_loan(
        interest_rate_per_period: float,
        loan_amount: float,
        payment_per_period: float,
        period: np.ndarray,
) -> np.ndarray:
    pass


@overload
def remaining_loan(
        interest_rate_per_period: float,
        loan_amount: float,
        payment_per_period: float,
        period: int,
) -> float:
    pass


def remaining_loan(
        interest_rate_per_period: float,
        loan_amount: float,
        payment_per_period: float,
        period: int | np.ndarray,
) -> float | np.ndarray:
    return (
            (loan_amount - payment_per_period / interest_rate_per_period)
            * (1 + interest_rate_per_period)**period
            + (payment_per_period / interest_rate_per_period)
    )


@dataclasses.dataclass
class Loan:
    amount: float
    interest_per_annum: float
    term_years: int
    periods_per_year: int

    @property
    def interest_rate_per_period(self) -> float:
        return self.interest_per_annum / self.periods_per_year

    def payment_per_period(self) -> float:
        return payment_per_period(
                interest_rate_per_period=self.interest_rate_per_period,
                loan_amount=self.amount,
                periods=self.periods_per_year * self.term_years,
        )

    def remaining_after(self, period: int):
        return remaining_loan(
                interest_rate_per_period=self.interest_rate_per_period,
                loan_amount=self.amount,
                payment_per_period=self.payment_per_period(),
                period=period,
        )

    def interest_paid_after(self, period: int) -> float:
        p = self.payment_per_period()
        total_paid = p * period
        remaining = self.remaining_after(period)
        return total_paid - (self.amount - remaining)


def go(loan: Loan):
    _, axes = plt.subplots(2)
    n = np.linspace(
            0,
            loan.term_years * loan.periods_per_year,
            loan.term_years * loan.periods_per_year - 1,
    )
    ax = axes[0]
    ax.plot(
            n,
            loan.remaining_after(n),
            linewidth=4,
            label="Remaining owed",
    )
    ax.grid()
    ax.set_xlabel("Month")

    ax = axes[1]
    ax.plot(
            n,
            loan.interest_paid_after(n),
            linewidth=4,
            label="Interest paid",
    )
    ax.grid()
    ax.set_xlabel("Month")
