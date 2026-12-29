name = input("Employee name: ").strip()
age = int(input("Age: "))
monthly_salary = float(input("Monthly salary: "))
experience_years = int(input("Years of experience: "))
performance_rating = int(input("Performance rating (1-5): "))
active_response = input("Is the employee currently active? (yes/no): ").strip().lower()

# Truthy and falsy values
is_active = bool(active_response) and active_response in {"yes", "y", "true", "1"}

if not name:
    name = "Unknown Employee"

# Promotion eligibility: nested conditions and multiple conditions
if not is_active:
    promotion_eligible = False
elif age < 21:
    promotion_eligible = False
elif experience_years < 3:
    promotion_eligible = False
else:
    if performance_rating >= 4:
        promotion_eligible = True
    else:
        promotion_eligible = False

# Bonus eligibility: and/or/not
if is_active and experience_years >= 2 and performance_rating >= 3:
    bonus_eligible = True
else:
    bonus_eligible = False

# Bonus percentage: if/elif/else
if performance_rating == 5:
    bonus_percentage = 15.0
elif performance_rating == 4:
    bonus_percentage = 10.0
elif performance_rating == 3:
    bonus_percentage = 5.0
else:
    bonus_percentage = 0.0

if not bonus_eligible:
    bonus_percentage = 0.0

# Salary loan eligibility
if is_active and monthly_salary >= 30000:
    if experience_years >= 2 or performance_rating >= 4:
        loan_eligible = True
    else:
        loan_eligible = False
else:
    loan_eligible = False

# Ternary operator
status = "Active" if is_active else "Inactive"
promotion_text = "Eligible" if promotion_eligible else "Not eligible"
bonus_text = "Qualifies" if bonus_eligible else "Does not qualify"
loan_text = "Eligible" if loan_eligible else "Not eligible"

# Complete employee profile
print("\nEmployee Profile")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Monthly salary: {monthly_salary:.2f}")
print(f"Years of experience: {experience_years}")
print(f"Performance rating: {performance_rating}")
print(f"Status: {status}")
print(f"Promotion: {promotion_text}")
print(f"Bonus: {bonus_text}")
print(f"Bonus percentage: {bonus_percentage:.1f}%")
print(f"Salary loan: {loan_text}")
