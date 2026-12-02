"""Margin calculations for pooled precious-metal collateral."""

from decimal import Decimal, InvalidOperation


_GRAMS_PER_TROY_OUNCE = Decimal("31.1034768")
_DAYS_PER_YEAR = Decimal("365")
_ZERO = Decimal("0")
_ONE = Decimal("1")


def _decimal(value: Decimal | int | str, name: str) -> Decimal:
    """Convert an exact numeric input to Decimal and reject non-finite values."""
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{name} must be a valid decimal number") from exc
    if not result.is_finite():
        raise ValueError(f"{name} must be finite")
    return result


def calculate_liquidation_margin_threshold(
    *,
    gross_weight_grams: Decimal | int | str,
    purity_fraction: Decimal | int | str,
    principal: Decimal | int | str,
    annual_simple_interest_rate: Decimal | int | str,
    days_outstanding: int,
    maintenance_ltv: Decimal | int | str,
    haircut_fraction: Decimal | int | str = Decimal("0"),
) -> Decimal:
    """Return the silver spot-price liquidation threshold per troy ounce.

    Bulk collateral is valued by its aggregate fine-silver content. The loan
    balance uses simple (non-compounding) interest on a 365-day basis. A
    liquidation threshold is reached when debt / eligible collateral value
    equals ``maintenance_ltv``; the collateral haircut reduces eligible value.

    All rates and fractions are decimals (for example, ``0.75`` means 75%).
    The returned value is in the same currency per troy ounce as ``principal``.
    This computes a threshold only; it does not initiate liquidation.
    """
    weight = _decimal(gross_weight_grams, "gross_weight_grams")
    purity = _decimal(purity_fraction, "purity_fraction")
    loan_principal = _decimal(principal, "principal")
    rate = _decimal(annual_simple_interest_rate, "annual_simple_interest_rate")
    ltv = _decimal(maintenance_ltv, "maintenance_ltv")
    haircut = _decimal(haircut_fraction, "haircut_fraction")

    if weight <= _ZERO:
        raise ValueError("gross_weight_grams must be greater than zero")
    if not (_ZERO < purity <= _ONE):
        raise ValueError("purity_fraction must be greater than 0 and at most 1")
    if loan_principal < _ZERO:
        raise ValueError("principal cannot be negative")
    if rate < _ZERO:
        raise ValueError("annual_simple_interest_rate cannot be negative")
    if isinstance(days_outstanding, bool) or not isinstance(days_outstanding, int):
        raise TypeError("days_outstanding must be an integer")
    if days_outstanding < 0:
        raise ValueError("days_outstanding cannot be negative")
    if not (_ZERO < ltv <= _ONE):
        raise ValueError("maintenance_ltv must be greater than 0 and at most 1")
    if not (_ZERO <= haircut < _ONE):
        raise ValueError("haircut_fraction must be at least 0 and less than 1")

    fine_silver_ounces = weight * purity / _GRAMS_PER_TROY_OUNCE
    debt_balance = loan_principal * (
        _ONE + rate * Decimal(days_outstanding) / _DAYS_PER_YEAR
    )
    eligible_ounces = fine_silver_ounces * (_ONE - haircut)

    return debt_balance / (eligible_ounces * ltv)
