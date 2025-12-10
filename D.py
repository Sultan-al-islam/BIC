# Find All Occurrences of a Pattern in a String
kamar="ATAT"
pattern="GATATATGCATATACTT"

l=[]

for i in range(len(pattern)-len(kamar)+1):
    st=pattern[i:i+len(kamar)]
    if st==kamar:
        l.append(i)


print(*l)
