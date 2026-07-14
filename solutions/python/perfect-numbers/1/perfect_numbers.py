def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    list_of_factors = []
    if number < 1:
        raise ValueError("Classification is only possible for positive integers.")
    for i in range(1, number):
        if number % i == 0:
            list_of_factors.append(i)
    sum_of_factors = sum(list_of_factors)
    if sum_of_factors == number:
        return "perfect"
    if sum_of_factors > number:
        return "abundant"
    return "deficient"
