def transform(legacy_data):
    transformed_score = {}
    for key, value in legacy_data.items():
        for letter in value:
            transformed_score[letter.lower()] = key
    return dict(sorted(transformed_score.items()))
