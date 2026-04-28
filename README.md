# DNA Sequence Analysis Using Python

A Python-based bioinformatics tool for analyzing DNA sequences from FASTA files. Computes nucleotide frequency, GC content, and translates coding sequences to protein — core preprocessing steps in genomics research and computational biology pipelines.

---

## Overview

DNA sequence analysis is a foundational step in bioinformatics — before any downstream genomics work (variant calling, gene expression analysis, protein function prediction), raw sequences must be characterised and validated. This tool automates three of the most fundamental analyses directly from standard FASTA input files, producing structured results ready for further processing or research reporting.

---

## Features

- **Nucleotide frequency analysis** — counts occurrences of A, T, G, C across the full sequence and reports distribution
- **GC content calculation** — computes the GC percentage, a key indicator of sequence stability and species identification
- **Protein translation** — translates coding DNA sequences to amino acid sequences using the standard genetic code
- **FASTA file parsing** — reads standard `.fasta` / `.fa` format input directly, no preprocessing required
- **Structured output** — results written to `output/results.txt` for easy downstream use or reporting

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.x |
| Input format | FASTA (`.fasta`, `.fa`) |
| Core techniques | String manipulation, file I/O, codon table mapping |
| Output | Plain text results file |

---

## Project Structure

```
DNA_Sequence_Analyzer/
├── data/
│   └── sample.fasta        # Input DNA sequence file (FASTA format)
├── src/
│   └── main.py             # Core analysis script
├── output/
│   └── results.txt         # Generated analysis results
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.x (no external libraries required — standard library only)

### Run

```bash
# Clone the repository
git clone https://github.com/BalamuruganBabu/DNA_Sequence_Analyzer.git
cd DNA_Sequence_Analyzer

# Place your FASTA file in the data/ folder
# Then run the analysis
cd src
python main.py
```

Results are saved to `output/results.txt`

---

## Example Input (FASTA format)

```
>sequence_1 Homo sapiens BRCA1 gene fragment
ATGCTAGCTAGCTAGCGATCGATCGATCGTAGCTAGCTAGCTAGCGATCGATCG
GCTAGCGATCGATCGATCGATCGTAGCTAGCTAGCTAGCGATCGATCGATCGAT
```

---

## Example Output

```
Sequence ID: sequence_1
Length: 112 bp

Nucleotide Frequency:
  A: 18 (16.07%)
  T: 22 (19.64%)
  G: 28 (25.00%)
  C: 44 (39.29%)

GC Content: 64.29%

Protein Translation:
  MLASDR...
```

---

## Core Concepts

**Nucleotide frequency** — the count and proportion of each of the four DNA bases (A, T, G, C) in a sequence. Imbalances can indicate sequencing errors, repeats, or species-specific patterns.

**GC content** — the percentage of bases that are guanine (G) or cytosine (C). Higher GC content correlates with greater thermal stability of the DNA double helix. Typically ranges from 25% to 75% across species.

**Protein translation** — the process of converting a DNA coding sequence into an amino acid chain using the standard codon table (every 3 nucleotides maps to one amino acid). Stops at the first stop codon (TAA, TAG, TGA).

---

## Applications

- Bioinformatics preprocessing pipelines
- Genomics coursework and academic research
- Validating sequencing output before downstream analysis
- Teaching tool for understanding molecular biology concepts computationally

---

## Author

**Balamurugan Babu**
B.Tech Information Technology, Adithya Institute of Technology, Coimbatore
[LinkedIn](https://linkedin.com/in/balamurugan1011) · [GitHub](https://github.com/BalamuruganBabu)

---

## License

MIT License — free to use, modify, and distribute.
