def label(colors):
    resistors_color_code = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}
    code = 0
    for i in range(2):
        code += resistors_color_code[colors[i]] * 10**(1-i)
    if colors[2] == "black":
        pass
    else:
        code = code * 10**(resistors_color_code[colors[2]])
    if code//1000 < 1:
        return str(code) + " ohms"
    if code//1000 >= 1 and code//1000000 < 1:
        return str(code//1000) + " kiloohms"
    if code//100000 >= 1 and code//1000000000 < 1:
        return str(code//1000000) + " megaohms"
    return str(code//1000000000) + " gigaohms"