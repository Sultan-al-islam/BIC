
# # Find the Most Frequent Words in a String
dna="ACGTTGCATGTCGCATGATGCATGAGAGCT"
k=4

word={}
mxcnt=0

for i in range(len(dna)-k+1):
    kmer=dna[i:i+k]

    if kmer in word:
        word[kmer]+=1
    else:
        word[kmer]=1
    mxcnt=max(mxcnt,word[kmer])


for i in word:
    if word[i]==mxcnt:
        print(i,end=' ')