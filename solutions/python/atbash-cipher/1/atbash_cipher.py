def encode(plain_text):
    temp_encoded = []
    for letter in plain_text.lower():
        if letter.isalnum():
            if letter.isalpha():
                new_char = chr(219 - ord(letter))
                temp_encoded.append(new_char)
            elif letter.isdigit():
                temp_encoded.append(letter)
    joined = "".join(temp_encoded)
    chunks = [joined[i:i+5] for i in range(0, len(joined), 5)]
    return " ".join(chunks)
    
def decode(ciphered_text):
    temp_decoded = []
    for letter in ciphered_text:
        if letter.isalpha():
                new_char = chr(219 - ord(letter))
                temp_decoded.append(new_char)
        elif letter.isdigit():
                temp_decoded.append(letter)
    return "".join(temp_decoded)