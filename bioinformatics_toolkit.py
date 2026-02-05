# -------- Bioinformatics Toolkit -------- #

genetic_code = {
    'ATG':'M', 'TTT':'F', 'TTC':'F',
    'TAA':'_', 'TAG':'_', 'TGA':'_'
}

def gc_content(dna):
    dna = dna.upper()
    return ((dna.count('G') + dna.count('C')) / len(dna)) * 100

def reverse_complement(dna):
    comp = {'A':'T','T':'A','G':'C','C':'G'}
    return ''.join(comp[b] for b in reversed(dna.upper()))

def codon_frequency(dna):
    dna = dna.upper()
    freq = {}
    for i in range(0, len(dna)-2, 3):
        codon = dna[i:i+3]
        freq[codon] = freq.get(codon, 0) + 1
    return freq

def translate_dna(dna):
    dna = dna.upper()
    protein = ""
    for i in range(0, len(dna)-2, 3):
        protein += genetic_code.get(dna[i:i+3], 'X')
    return protein

def read_fasta(filename):
    seq = ""
    with open(filename) as f:
        for line in f:
            if not line.startswith(">"):
                seq += line.strip()
    return seq

# -------- MENU -------- #

while True:
    print("\nBIOINFORMATICS TOOLKIT")
    print("1. GC Content")
    print("2. Reverse Complement")
    print("3. Codon Frequency")
    print("4. DNA to Protein Translation")
    print("5. Read FASTA File")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        dna = input("Enter DNA sequence: ")
        print("GC Content:", round(gc_content(dna), 2), "%")

    elif choice == '2':
        dna = input("Enter DNA sequence: ")
        print("Reverse Complement:", reverse_complement(dna))

    elif choice == '3':
        dna = input("Enter DNA sequence: ")
        freq = codon_frequency(dna)
        for c, n in freq.items():
            print(c, ":", n)

    elif choice == '4':
        dna = input("Enter DNA sequence: ")
        print("Protein Sequence:", translate_dna(dna))

    elif choice == '5':
        file = input("Enter FASTA filename: ")
        seq = read_fasta(file)
        print("Sequence:", seq)
        print("Length:", len(seq))

    elif choice == '6':
        print("Exiting Toolkit. Bye!")
        break

    else:
        print("Invalid choice. Try again.")
