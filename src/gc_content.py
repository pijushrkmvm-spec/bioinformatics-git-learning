def gc_content(sequence):
    """
    Calculate GC content of a DNA sequence
    """
    sequence = sequence.upper()
    sequence = ''.join(base for base in sequence if base in "ATGC")

    if len(sequence) == 0:
        return 0

    g = sequence.count("G")
    c = sequence.count("C")
    return (g + c) / len(sequence) * 100

# Comment