#simple intrest calculator
"""def calculate_simple_interest(principal, rate, time):
    
    Calculate simple interest.

    Parameters:
    principal (float): The principal amount.
    rate (float): The annual interest rate (in percentage).
    time (float): The time in years.

    Returns:
    float: The simple interest calculated.
    
    # Convert rate from percentage to decimal
    rate_decimal = rate / 100

    # Calculate simple interest
    simple_interest = principal * rate_decimal * time

    return simple_interest
"""
principal=10000
rate=7
time=5
simple_interest = (principal * rate * time) / 100
print("Simple Interest:", simple_interest)

#compound interest calculator
"""def calculate_compound_interest(principal, rate, time, n):
    
    Calculate compound interest.

    Parameters:
    principal (float): The principal amount.
    rate (float): The annual interest rate (in percentage).
    time (float): The time in years.
    n (int): The number of times interest is compounded per year.

    Returns:
    float: The compound interest calculated.
    
    # Convert rate from percentage to decimal
    rate_decimal = rate / 100

    # Calculate compound interest using the formula A = P(1 + r/n)^(nt)
    amount = principal * (1 + rate_decimal / n) ** (n * time)

    # Compound interest is the total amount minus the principal
    compound_interest = amount - principal

    return compound_interest"""

compound_interest = principal * (1 + rate / 100) ** time - principal
print("Compound Interest:", compound_interest)
