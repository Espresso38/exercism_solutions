def is_armstrong_number(number):
    number_of_digits = len(str(number))
    sum_of_raised_digits = 0
    for i in range(number_of_digits):
        sum_of_raised_digits += int(str(number)[i]) ** number_of_digits
    return sum_of_raised_digits == number
