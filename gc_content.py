def gc_content(sequence):
    """
    Calculate GC content of a DNA sequence
    """
    sequence = sequence.upper()
    g = sequence.count("G")
    c = sequence.count("C")
    return (g + c) / len(sequence) * 100
