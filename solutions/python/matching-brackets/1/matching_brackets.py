def is_paired(input_string):
    brackets = []
    braces = []
    parentheses = []
    brackets_left = 0
    brackets_right = 0
    braces_left = 0
    braces_right = 0
    parentheses_left = 0
    parentheses_right = 0
    is_open = False
    level = 0
    for letter in input_string:
        if brackets_left < brackets_right or braces_left < braces_right or parentheses_left < parentheses_right:
            return False
        if letter == "[":
            brackets_left += 1
            if is_open:
                level += 1
            else:
                is_open = True
            brackets.append(level)
        if letter == "]":
            brackets_right += 1
            if is_open:
                if len(brackets) == 0:
                    return False
                pop = brackets.pop()
                if pop != level:
                    return False
                level -= 1
            else:
                return False
        if letter == "{":
            braces_left += 1
            if is_open:
                level += 1
            else:
                is_open = True
            braces.append(level)
        if letter == "}":
            braces_right += 1
            if is_open:
                if len(braces) == 0:
                    return False
                pop = braces.pop()
                if pop != level:
                    return False
                level -= 1
            else:
                return False
        if letter == "(":
            parentheses_left += 1
            if is_open:
                level += 1
            else:
                is_open = True
            parentheses.append(level)
        if letter == ")":
            parentheses_right += 1
            if is_open:
                if len(parentheses) == 0:
                    return False
                pop = parentheses.pop()
                if pop != level:
                    return False
                level -= 1
            else:
                return False
    return brackets_left == brackets_right and braces_left == braces_right and parentheses_left == parentheses_right
