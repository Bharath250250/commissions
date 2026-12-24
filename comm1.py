def calculate_commission(sales_amount):
    commission_rate = 0.20
    commission = sales_amount * commission_rate
    return commission
def validate_sales(sales_amount):
    if sales_amount < 0:
        raise ValueError("Sales cannot be negative")
    return True

if __name__ == "__main__":
    advisor = "Ravi"
    sales = 10000

    result = calculate_commission(sales)

    print("Advisor:", advisor)
    print("Sales Amount:", sales)
    print("Commission:", result)
