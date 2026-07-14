def is_valid(isbn):
    isbn = isbn.replace("-", "")
    length_of_isbn = len(isbn)
    if length_of_isbn != 10:
        return False
    result = 0
    for i in range(len(isbn)):
        if i < 9 and ord(isbn[i]) > 64 and ord(isbn[i]) < 91:
            return False
        if i < 9:
            result += int(isbn[i]) * (10-i)
        else:
            if ord(isbn[i]) > 64 and ord(isbn[i]) < 91 and isbn[i] != "X":
                return False
            if isbn[i] == "X":
                result += 10
            else:
                result += int(isbn[i])
    if result % 11 == 0:
        return True
    return False
         
