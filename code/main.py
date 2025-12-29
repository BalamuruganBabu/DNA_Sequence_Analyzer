from analysis import *

def read_fasta(file_path):
    with open(file_path) as f:
        seq = ""
        for line in f:
            if not line.startswith(">"):
                seq += line.strip()
        return seq


def main():
    dna = read_fasta("data/sample.fasta")

    counts = count_nucleotides(dna)
    gc = gc_content(dna)
    protein = translate_dna(dna)

    print("DNA Length:", len(dna))
    print("Nucleotide Count:", counts)
    print("GC Content:", round(gc, 2))
    print("Protein Sequence:", protein)

    # ✅ WRITE RESULTS TO FILE (INSIDE main)
    with open("output/results.txt", "w") as f:
        f.write("DNA Sequence Analysis Results\n")
        f.write("--------------------------------\n")
        f.write(f"Length: {len(dna)}\n")
        f.write(f"Nucleotide Count: {counts}\n")
        f.write(f"GC Content: {round(gc,2)}%\n")
        f.write(f"Protein Sequence: {protein}\n")


if __name__ == "__main__":
    main()
