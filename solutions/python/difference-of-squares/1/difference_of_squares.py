def square_of_sum(number):
    algebraic_sum = ((1 + number)*number)/2
    return algebraic_sum ** 2


def sum_of_squares(number):
    value = number*(number+1)*((2*number)+1)/6
    return value

    
def difference_of_squares(number):
    return square_of_sum(number) - sum_of_squares(number)
