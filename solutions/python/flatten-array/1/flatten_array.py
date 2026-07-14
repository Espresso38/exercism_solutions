def flatten(iterable):
    flatten_list = []
    for box in iterable:
        temp_box = box
        if type(box) is not list and box != None:
            flatten_list.append(box)
        if type(box) is list:
            flatten_list.extend(flatten(box))
    return flatten_list
                
