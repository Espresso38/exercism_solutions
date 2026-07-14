def two_fer(*name):
    if not name:
        return "One for you, one for me."
    persons_name = name[0]
    return f"One for {persons_name}, one for me."
