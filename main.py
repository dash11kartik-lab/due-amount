def calculate_due_amount(total_bill, amount_paid):
    remaining_balance = total_bill - amount_paid
    return remaining_balance
try:
    bill_amount = float(input("Enter the total bill amount: $"))
    payment_amount = float(input("Enter the amount paid by the customer: $"))
    due_amount = calculate_due_amount(bill_amount, payment_amount)  
    if due_amount > 0:
        print(f"\nInsufficient payment. The remaining amount due is: ${due_amount:.2f}")
    elif due_amount < 0:
        change_owed = abs(due_amount)
        print(f"\nPayment successful. Change to be returned to the customer is: ${change_owed:.2f}")
    else:
        print("\nPayment successful. The bill is fully paid with no remaining balance.")

