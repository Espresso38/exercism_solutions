def is_isogram(string):
    string = string.lower()
    letters = []
    for letter in string:
        if ord(letter) > 96 and ord(letter) < 123:
            if letter in letters:
                return False
            letters.append(letter)
    return True
