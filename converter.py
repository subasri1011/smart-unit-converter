"""A friendly command-line unit converter."""

LENGTH_TO_METERS = {"km": 1000.0, "m": 1.0, "cm": 0.01, "inch": 0.0254}
WEIGHT_TO_KG = {"kg": 1.0, "g": 0.001, "lb": 0.45359237}
TEMPERATURE_UNITS = {"c", "f", "k"}


def convert_length(value, from_unit, to_unit):
    """Convert a length between km, m, cm, and inch."""
    source, target = from_unit.lower(), to_unit.lower()
    if source not in LENGTH_TO_METERS or target not in LENGTH_TO_METERS:
        raise ValueError("Unknown length unit. Use km, m, cm, or inch.")
    meters = value * LENGTH_TO_METERS[source]
    return meters / LENGTH_TO_METERS[target]


def convert_weight(value, from_unit, to_unit):
    """Convert a weight between kg, g, and lb."""
    source, target = from_unit.lower(), to_unit.lower()
    if source not in WEIGHT_TO_KG or target not in WEIGHT_TO_KG:
        raise ValueError("Unknown weight unit. Use kg, g, or lb.")
    kilograms = value * WEIGHT_TO_KG[source]
    return kilograms / WEIGHT_TO_KG[target]


def convert_temperature(value, from_unit, to_unit):
    """Convert a temperature between Celsius, Fahrenheit, and Kelvin."""
    source, target = from_unit.lower(), to_unit.lower()
    if source not in TEMPERATURE_UNITS or target not in TEMPERATURE_UNITS:
        raise ValueError("Unknown temperature unit. Use C, F, or K.")

    # Convert the input to Celsius first.
    if source == "c":
        celsius = value
    elif source == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15 - 1e-10:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")

    if target == "c":
        return celsius
    if target == "f":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def read_number():
    """Keep asking until the user enters a valid number."""
    while True:
        raw_value = input("Enter value: ").strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number (for example, 12 or 3.5).")


def run_converter():
    """Run the interactive menu until the user chooses to quit."""
    conversions = {
        "1": ("Length", convert_length, "km, m, cm, inch"),
        "2": ("Weight", convert_weight, "kg, g, lb"),
        "3": ("Temperature", convert_temperature, "C, F, K"),
    }

    print("=== Smart Unit Converter ===")
    while True:
        print("\nChoose a category:")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")
        choice = input("Your choice: ").strip()

        if choice == "4":
            print("Goodbye!")
            break
        if choice not in conversions:
            print("Please choose 1, 2, 3, or 4.")
            continue

        name, conversion_function, units = conversions[choice]
        print(f"{name} units: {units}")
        value = read_number()
        from_unit = input("Convert from: ").strip()
        to_unit = input("Convert to: ").strip()

        try:
            result = conversion_function(value, from_unit, to_unit)
            print(f"{value:g} {from_unit} = {result:.6g} {to_unit}")
        except ValueError as error:
            print(f"Conversion error: {error}")

        again = input("Convert again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Goodbye!")
            break


if __name__ == "__main__":
    run_converter()
