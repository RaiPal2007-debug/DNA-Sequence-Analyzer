
# ==================================
# DNA SEQUENCE ANALYZER
# ==================================

# Step 1: Take DNA sequence from user
dna = input("Enter your DNA sequence: ").upper()

# Step 2: Validate DNA sequence
valid_bases = "ATGC"
valid = True

for base in dna:
    if base not in valid_bases:
        valid = False
        break

# Step 3: Check validity
if not valid or dna == "":
    print("\nInvalid DNA sequence!")
    print("Please enter a sequence containing only A, T, G and C.")

else:

    # Step 4: Count nucleotides
    A = dna.count("A")
    T = dna.count("T")
    G = dna.count("G")
    C = dna.count("C")

    # Step 5: Calculate sequence length
    length = len(dna)

    # Step 6: Calculate GC and AT content
    gc = ((G + C) / length) * 100
    at = ((A + T) / length) * 100

    # Step 7: Display DNA analysis report
    print("\n================================")
    print("       DNA ANALYSIS REPORT")
    print("================================")

    print("DNA Sequence:", dna)
    print("Sequence Length:", length)

    print("\n--- NUCLEOTIDE FREQUENCY ---")

    print("Adenine (A):", A)
    print("Thymine (T):", T)
    print("Guanine (G):", G)
    print("Cytosine (C):", C)

    print("\n--- BASE COMPOSITION ---")

    print("GC Content:", round(gc, 2), "%")
    print("AT Content:", round(at, 2), "%")

    # Step 8: Interpret GC content
    print("\n--- BIOLOGICAL INTERPRETATION ---")

    if gc > 50:
        print("The DNA sequence is GC-rich.")

    elif gc < 50:
        print("The DNA sequence is AT-rich.")

    else:
        print("The DNA sequence has equal GC and AT content.")

    print("\nDNA Analysis Completed Successfully!")
    print("================================")
