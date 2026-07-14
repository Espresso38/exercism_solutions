def rotate(text, key):
    rotated_text = ""
    for letter in text:
        if ord(letter) > 64 and ord(letter) < 91:
            if ord(letter) + key > 90:
                rotated_text += chr(ord(letter)+key-26)
            else:
                rotated_text += chr(ord(letter)+key)    
        if ord(letter) > 96 and ord(letter) < 123:
            if ord(letter) + key > 122:
                rotated_text += chr(ord(letter)+key-26)
            else:
                rotated_text += chr(ord(letter)+key)
        if letter.isalnum() == False or letter.isnumeric():
            rotated_text += letter
    return rotated_text