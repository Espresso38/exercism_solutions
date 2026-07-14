def value(colors):
    resistors_color_code = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}
    code = ""
    for i in range(2):
        code += str(resistors_color_code[colors[i]])
    return int(code)
