
#Find a Position in a Genome Minimizing the Skew 
dna="CCTATCGGTGGATTAGCATGTCCCTGTACGTTTCGCCGCGAACTAGTTCACACGGCTTGATGGCAAATGGTTTTTCCGGCGACCGTAATCGTCCACCGAG"

skew=0
skews=[]

for ch in dna:
    if ch=='G':
        skew+=1
    elif ch=='C':
        skew-=1
    skews.append(skew)


mnskew=min(skews)

pos=[]

for i in range(0,len(skews)):
    if skews[i]==mnskew:
        pos.append(i+1)


print(*pos)
