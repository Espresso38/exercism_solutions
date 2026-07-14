def append(list1, list2):
    return list1 + list2


def concat(lists):
    concated_list = []
    for list in lists:
        for item in list:
            concated_list.append(item)
    return concated_list


def filter(function, list):
    filtered_list = []
    for item in list:
        if function(item):
            filtered_list.append(item)
    return filtered_list


def length(list):
    length_of_list = 0
    for item in list:
        length_of_list += 1
    return length_of_list


def map(function, list):
    mapped_list = []
    for item in list:
        mapped_list.append(function(item))
    return mapped_list
    

def foldl(function, list, initial):
    accumulator = initial
    for item in list:
        accumulator = function(accumulator, item)
    return accumulator


def foldr(function, list, initial):
    accumulator = initial
    for item in list[::-1]:
        accumulator = function(accumulator, item)
    return accumulator


def reverse(list):
    reversed_list = []
    for item in list[::-1]:
        reversed_list.append(item)
    return reversed_list
