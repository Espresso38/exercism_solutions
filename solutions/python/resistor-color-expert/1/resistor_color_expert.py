def resistor_label(colors):
    resistors_color_code = {
        "black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
        "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9
    }
    resistors_color_tolerance = {
        "grey": "0.05%", "violet": "0.1%", "blue": "0.25%", "green": "0.5%",
        "brown": "1%", "red": "2%", "gold": "5%", "silver": "10%"
    }
    if len(colors) == 1 and colors[0] == "black":
        return "0 ohms"
    tolerance_band = colors[-1]
    multiplier_band = colors[-2]
    value_bands = colors[:-2]
    base_value_str = "".join(str(resistors_color_code[color]) for color in value_bands)
    multiplier = 10 ** resistors_color_code[multiplier_band]
    total_ohms = int(base_value_str) * multiplier
    units = ["ohms", "kiloohms", "megaohms", "gigaohms"]
    unit_index = 0

    while total_ohms >= 1000 and total_ohms % 1000 == 0 and unit_index < len(units) - 1:
        total_ohms //= 1000
        unit_index += 1
    if total_ohms >= 1000:
        total_ohms = total_ohms / 1000
        unit_index += 1
    tolerance = resistors_color_tolerance[tolerance_band]
    return f"{total_ohms} {units[unit_index]} ±{tolerance}"