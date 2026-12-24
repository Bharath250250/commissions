def calculate_commission(sales_amount):
    commission_rate = 0.10
    commission = sales_amount * commission_rate
    return commission


if __name__ == "__main__":
    advisor = "Ravi"
    sales = 10000

    result = calculate_commission(sales)

    print("Advisor:", advisor)
    print("Sales Amount:", sales)
    print("Commission:", result)
