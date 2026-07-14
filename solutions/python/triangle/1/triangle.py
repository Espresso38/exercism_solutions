def equilateral(sides):
    a, b, c = sides
    if a == 0 or b == 0 or c == 0:
        return False
    if a + b < c or b + c < a or a + c < b:
        return False
    if a == b == c:
        return True
    return False

def isosceles(sides):
    a, b, c = sides
    if a == 0 or b == 0 or c == 0:
        return False
    if a + b < c or b + c < a or a + c < b:
        return False
    if a == b or a == c or b == c:
        return True
    return False

def scalene(sides):
    a, b, c = sides
    if a + b < c or b + c < a or a + c < b:
        return False
    if equilateral(sides) or isosceles(sides):
        return False
    return True