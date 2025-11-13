# Simple Tax Calculator

# Get user income
income = float(input("Enter your annual income: "))

# Define tax rate based on income slabs
if income <= 600000:
    tax = 0
elif income <= 1200000:
    tax = (income - 600000) * 0.05
elif income <= 2400000:
    tax = 30000 + (income - 1200000) * 0.10
else:
    tax = 150000 + (income - 2400000) * 0.15

# Display result
print(f"Your total tax is: Rs {tax:.2f}")
print(f"Your net income after tax: Rs {income - tax:.2f}")
