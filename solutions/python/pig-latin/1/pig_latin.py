def translate(text):
    words = text.split()
    vowels = {'a', 'e', 'i', 'o', 'u'}
    new_words = []
    
    for word in words:
        if word[0] in vowels or word.startswith("xr") or word.startswith("yt"):
            new_words.append(word + "ay")
            continue

        qu_index = word.find("qu")
        if qu_index != -1 and all(char not in vowels for char in word[:qu_index]):
            split_point = qu_index + 2
            new_words.append(word[split_point:] + word[:split_point] + "ay")
            continue
            
        y_index = word.find("y", 1)
        if y_index != -1 and all(char not in vowels for char in word[:y_index]):
            new_words.append(word[y_index:] + word[:y_index] + "ay")
            continue

        for index, letter in enumerate(word):
            if letter in vowels:
                new_words.append(word[index:] + word[:index] + "ay")
                break
                
    return ' '.join(new_words)