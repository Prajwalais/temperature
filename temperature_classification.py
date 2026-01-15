# temperature_classification.py

def classify_temperature(temp):
    if temp < 20:
        status = "Cold"
    elif 20 <= temp <= 30:
        status = "Normal"
    else:
        status = "Hot"

    result = (
        f"Temperature : {temp}°C\n"
        f"Status      : {status}"
    )

    return result


if __name__ == "__main__":
    temp = 25
    print(classify_temperature(temp))
