def sum_of_multiples(limit, multiples):
    list_of_energy_points = set()
    for value in multiples:
        if value == 0:
            continue
        i = 1
        current_multipler = value
        while current_multipler < limit:
            list_of_energy_points.add(current_multipler)
            i += 1
            current_multipler = value * i
    return sum(list_of_energy_points)
            
    
