def find_anagrams(word, candidates):
    list_of_anagrams = []
    for candidate in candidates:
        if len(candidate) != len(word) or candidate.lower() == word.lower():
            continue
        if sorted(candidate.lower()) == sorted(word.lower()):
            list_of_anagrams.append(candidate)
    return list_of_anagrams
            