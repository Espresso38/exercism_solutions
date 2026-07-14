def reverse(text):
    pass
    reversed_text = ""
    for i in range(1, len(text)+1):
        reversed_text += text[-i]
    return reversed_text