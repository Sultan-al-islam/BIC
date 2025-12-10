# Compute the Number of Times a Pattern Appears in a Text
text ="GCGCG"
pattern="GCG"

cnt=0
for i in range(0,len(text)-len(pattern)+1):
    if text[i:i+len(pattern)]==pattern:
        cnt=cnt+1


print(cnt)
