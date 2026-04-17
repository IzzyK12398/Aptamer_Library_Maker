############################################################################
# author: Isabel Kennard
# date: 25/03/2026
# title: random DNA aptamer library generator
###########################################################################

## Instructions
# run code and enter information as prompted, a .txt file with the sequences will 
# be produced and appear in your working directory

import random

def generate_aptamer_library(n_sequences, forward_primer, reverse_primer,
                             wobble_length, output_filename):
    """
    Generate a random DNA aptamer library in the format:
    [forward primer][wobble region][reverse primer][;]
    with one sequence per line in a .txt file.
    """
    bases = ['A', 'C', 'G', 'T']

    with open(output_filename, 'w') as f:
        for _ in range(n_sequences):
            wobble = ''.join(random.choice(bases) for _ in range(wobble_length))
            sequence = f"{forward_primer}{wobble}{reverse_primer};"
            f.write(sequence + "\n")


if __name__ == "__main__":
    # User inputs
    n = int(input("How many sequences to generate? "))
    fwd = input("Enter forward primer (DNA, e.g. ACGT...): ").strip().upper()
    rev = input("Enter reverse primer (DNA, e.g. ACGT...): ").strip().upper()
    wobble_len = int(input("Length of wobble region (e.g. 40): "))
    out_file = input("Output filename (e.g. aptamer_library.txt): ").strip()

    if not out_file:
        out_file = "aptamer_library.txt"

    generate_aptamer_library(n, fwd, rev, wobble_len, out_file)
    print(f"Generated {n} sequences in {out_file}")

