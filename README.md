DNA / RNA Sequence Analyzer

This program reads a nucleotide sequence, tells whether it is DNA or RNA, and finds the protein it codes for.

Rules for the sequence
Only the letters A, T, C, G and U are allowed, in upper or lower case.
T and U cannot be in the same sequence.
The sequence needs at least one T or one U. Without them, it could be DNA or RNA.
If a rule is broken, the program asks for another sequence.
Rules used by the program
1. DNA or RNA
A sequence with T is DNA.
A sequence with U is RNA.
2. Transcription
From DNA to RNA, each T becomes U.
From RNA to DNA, each U becomes T.
The DNA is treated as the coding strand.
3. Complementary strand
A pairs with T.
C pairs with G.
4. Translation
The RNA is read 3 letters at a time. Each group of 3 is a codon.
Translation starts at the first AUG, which gives the amino acid Met.
Each codon adds one amino acid to the protein.
Translation ends at the first stop codon: UAA, UAG or UGA. A stop codon adds no amino acid.
Without AUG, there is no protein.
