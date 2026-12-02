import pytest
from core.engines.fair_amortization import calculate_fair_loan_state

def test_linear_fair_amortization_calculation():
    # Arrange variables: Principal, interest rate, timeline, defaults
    principal = 100000.0
    base_rate = 0.10
    days = 365
    
    # Act: Calculate state for high reputation score user (No delay)
    result = calculate_fair_loan_state(principal, base_rate, days, False, 1000)
    
    # Assert: Verify that maximum reputation discount (2%) was correctly stripped from 10% base rate
    assert result["applied_annual_rate_percentage"] == 8.0
    assert result["accumulated_interest"] == 8000.0
    assert result["fair_penalty_charge"] == 0.0
    assert result["total_payable_outstanding"] == 108000.0

def test_delayed_payment_penalty_is_purely_linear():
    principal = 100000.0
    base_rate = 0.10
    days = 365
    
    # Act: Calculate state for 0 reputation user with payment flags triggered
    result = calculate_fair_loan_state(principal, base_rate, days, True, 0)
    
    # Assert: Should maintain full base rate (10%) and add pure 2% non-compounding delay penalty
    assert result["applied_annual_rate_percentage"] == 10.0
    assert result["accumulated_interest"] == 10000.0
    assert result["fair_penalty_charge"] == 2000.0
    assert result["total_payable_outstanding"] == 112000.0
