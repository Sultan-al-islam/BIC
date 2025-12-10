# Find the Reverse Complement of a String 
patter ="AAAACCCGGT"

com=""
for nuc in patter:
    if nuc=='A':
        com+='T'
    elif nuc=='T':
        com+='A'
    elif nuc=='G':
        com+='C'
    elif nuc=='C':
        com+='G'
    
print(com[::-1])