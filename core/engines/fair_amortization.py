import datetime
from typing import Dict, Any

def calculate_fair_loan_state(
    principal: float,
    annual_interest_rate: float,
    days_elapsed: int,
    is_payment_delayed: bool,
    reputation_score: int
) -> Dict[str, Any]:
    """
    Calculates loan outstanding using GOBP First-Principles: 
    Enforces pure simple interest and rewards high reputation scores.
    """
    # Reputation-based risk premium mitigation
    reputation_discount = min(0.02, (reputation_score / 1000) * 0.02)
    adjusted_annual_rate = max(0.04, annual_interest_rate - reputation_discount)
    
    # Pure Linear Simple Interest Calculation (No Compounding)
    daily_rate = adjusted_annual_rate / 365.0
    accumulated_interest = principal * daily_rate * days_elapsed
    
    # Non-exploitative penalty logic (Flat, predictable overhead if delayed)
    penalty_accrual = 0.0
    if is_payment_delayed:
        # Fixed 2% flat annual penalty overhead on principal, never compounded
        penalty_accrual = principal * (0.02 / 365.0) * days_elapsed

    total_outstanding = principal + accumulated_interest + penalty_accrual
    
    return {
        "principal": round(principal, 2),
        "applied_annual_rate_percentage": round(adjusted_annual_rate * 100, 2),
        "accumulated_interest": round(accumulated_interest, 2),
        "fair_penalty_charge": round(penalty_accrual, 2),
        "total_payable_outstanding": round(total_outstanding, 2)
    }

if __name__ == "__main__":
    # Test case: ₹1,000,000 loan, 12% baseline interest, 30 days elapsed, delayed payment
    mock_loan = calculate_fair_loan_state(1000000, 0.12, 30, True, 850)
    print("Mock Output for Open-Source Devs:\n", mock_loan)
