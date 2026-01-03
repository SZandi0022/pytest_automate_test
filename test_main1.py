import pytest
import sys
from main1 import get_speed


@pytest.fixture
def start_yhe_engine():
    print(" Engine started...\n")
    yield
    print("Machin is turned off...")

def test_get_speed(start_yhe_engine):
    assert get_speed(90) == "fast"
    print(get_speed(90))
def test_get_speed2(start_yhe_engine):
    assert get_speed(40) == "normal"
    print(get_speed(40))
def test_get_speed3(start_yhe_engine):
    assert get_speed(10) == "slow"
    print(get_speed(10))


def test_get_multi_assertion(start_yhe_engine):
    print("\n test started ")
    expected_value = "fast"
    print(expected_value)
    actual_value = get_speed(120)
    print(actual_value)
    assert actual_value == expected_value
    assert get_speed(10) == "slow"
    assert get_speed(40) == "normal"