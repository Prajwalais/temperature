# test_temperature_classification.py
from temperature_classification import classify_temperature


def test_temperature_classification():
    expected_output = (
        "Temperature : 25°C\n"
        "Status      : Normal"
    )

    assert classify_temperature(25) == expected_output
