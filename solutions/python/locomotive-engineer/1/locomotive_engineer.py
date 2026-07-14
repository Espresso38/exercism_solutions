"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    list_of_wagons = []
    for wagon in args:
        list_of_wagons.append(wagon)
    return list_of_wagons


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    wagon_a, wagon_b, first_wagon, *rest_wagons = each_wagons_id
    fixed_wagons = [first_wagon, *missing_wagons, *rest_wagons, wagon_a, wagon_b] 
    return fixed_wagons


def add_missing_stops(route, **kwargs):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    stations = kwargs
    stops = []
    for value in stations.values():
        stops.append(value)
    route["stops"] = stops
    return route

def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    return route | more_route_information


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    wagon_depot = []
    wagon_a, wagon_b, wagon_c = wagons_rows
    for i in range(3):
        wagons_in_row = []
        wagons_in_row.append(wagon_a[i])
        wagons_in_row.append(wagon_b[i])
        wagons_in_row.append(wagon_c[i])
        wagon_depot.append(wagons_in_row)
    return wagon_depot
        
