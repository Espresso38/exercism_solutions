def proteins(strand):
    stop = ['UAA', 'UAG', 'UGA']
    amino_acid = {'AUG': 'Methionine', 'UUU': 'Phenylalanine', 'UUC': 'Phenylalanine', 'UUA': 'Leucine', 'UUG': 'Leucine', 'UCU': 'Serine', 'UCC': 'Serine', 'UCA': 'Serine', 'UCG': 'Serine', 'UAU': 'Tyrosine', 'UAC': 'Tyrosine', 'UGU': 'Cysteine', 'UGC': 'Cysteine', 'UGG': 'Tryptophan'}
    proteins = []
    for acid_one, acid_two, acid_three in zip(*[iter(strand)] * 3):
        acid = acid_one + acid_two + acid_three
        if acid in stop:
            return proteins
        proteins.append(amino_acid[acid])
    return proteins
