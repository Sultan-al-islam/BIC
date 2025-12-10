# Find Patterns Forming Clumps in a String

dna="CGGACTCGACAGATGTGAAGAAATGTGAAGACTGAGTGAAGAGAAGAGGAAACACGACACGACATTGCGACATAATGTACGAATGTAATGTGCCTATGGC"

k=5
l=75
t=4
ans=set()

for i in range(len(dna)-l+1):
    kmer=dna[i:i+l]
    dis={}
    for j in range(len(kmer)-k+1):
        st=kmer[j:j+k]
        if st in dis:
            dis[st]+=1
        else:
            dis[st]=1
        if dis[st]>=t:
            ans.add(st)

for i in ans:
    print(i,end=' ')
            

