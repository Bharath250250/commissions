from comm1 import calculate_commission


def test_commission_calculation():
    result = calculate_commission(10000)
    assert result == 1000


def test_zero_sales():
    result = calculate_commission(0)
    assert result == 0


def test_different_sales():
    result = calculate_commission(20000)
    assert result == 2000
