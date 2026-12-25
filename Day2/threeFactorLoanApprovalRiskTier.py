credit_score = 780
annual_income = 900000
debt_ratio = 32  # percentage

if credit_score < 600:
    decision = "Rejected"
elif credit_score >= 750 and debt_ratio <= 40:
    decision = "Approved (Prime 9.0%)"
elif 600 <= credit_score <= 749 and debt_ratio <= 35 and annual_income >= 400000:
    decision = "Approved (Standard 11.5%)"
else:
    decision = "Manual Review"

print(f"Loan Decision: {decision}")