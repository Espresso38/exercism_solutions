def square_root(number):
    divided_numbers = []
    i = 2
    divided_number = number
    while i <= number/2:
        if divided_number % i == 0:
            divided_numbers.append(i)
            divided_number = divided_number/i
        else:
            i += 1
    check = 1
    divided_numbers = divided_numbers[::2]
    for divided in divided_numbers:
        check = check * divided
    return check