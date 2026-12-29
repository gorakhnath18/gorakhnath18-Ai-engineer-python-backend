# Age calculator
from datetime import date

birth_date = date(2004, 1, 31)
today = date.today()

years = today.year - birth_date.year
months = today.month - birth_date.month
days = today.day - birth_date.day

if days < 0:
    months -= 1
    previous_month = date(today.year, today.month, 1)
    previous_month = previous_month.replace(day=1)
    previous_month_end = previous_month - date.resolution
    days += previous_month_end.day

if months < 0:
    years -= 1
    months += 12

print(f"Age: {years} years, {months} months, {days} days")
