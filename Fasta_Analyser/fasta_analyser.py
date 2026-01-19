# This script reads a fasta file and analyses:
# Total sequences
# Average sequence length
# Longest sequence
# Shortest sequence
# Filters out sequences with length between 550-650
# Stores filtered sequences to a new fasta file

from Bio import SeqIO
from Bio.SeqIO import parse
from Bio.SeqRecord import SeqRecord
from Bio.Seq import Seq

file = open("ls_orchid.fasta.txt")

sequence_count = 0
total_length = 0

records = parse(file, "fasta")
for record in records:
    sequence_count+=1
    total_length+=len(record.seq)

print("Total Number of Sequences: ", sequence_count)
print(f"Average sequence length: {total_length/sequence_count:.2f}")

longest_seq = max(parse("ls_orchid.fasta.txt", "fasta"),
key=lambda a: len(a.seq))
print("\nLongest Sequence: ")
print("Id: %s" % longest_seq.id) 
print("Name: %s" % longest_seq.name)
print("Lenght: ", len(longest_seq.seq)) 
print("Description: %s" % longest_seq.description) 
print("Sequence Data: %s\n" % longest_seq.seq)

shortest_seq = min(parse("ls_orchid.fasta.txt", "fasta"),
key = lambda a: len(a.seq))
print("\nShortest Sequence: ")
print("Id: %s" % shortest_seq.id) 
print("Name: %s" % shortest_seq.name)
print("Lenght: ", len(shortest_seq.seq)) 
print("Description: %s" % shortest_seq.description) 
print("Sequence Data: %s\n" % shortest_seq.seq)

input = "ls_orchid.fasta.txt"
output = "output.fasta.txt"
min_length = 550
max_length = 650

with open(input) as infile, open(output, "w") as outfile:
    sequences = parse(infile, "fasta")
    filtered_records = (sequence for sequence in sequences if min_length<=len(sequence.seq)<=max_length)
    SeqIO.write(filtered_records, outfile, "fasta")