import pytest
from billing import add_gst

def test_default_rate():
    assert add_gst(100) == 118.0

@pytest.mark.parametrize("amount, rate, expected", [
    (0, 0.18, 0), (50, 0.05, 52.5), (10, 0.0, 10),
])
def test_many_cases(amount, rate, expected):
    assert add_gst(amount, rate) == pytest.approx(expected)

def test_negative_rejected():
    with pytest.raises(ValueError, match=">= 0"):
        add_gst(-1)

@pytest.fixture
def cart():                               # shared test data
    return [100, 250]

def test_cart_total(cart):
    assert sum(add_gst(x) for x in cart) == 413.0
