n=int(input())
dna=list(input())
dic_dna={"AA" : "A", "AG" : "C", "AC" : "A", "AT" : "G", "GA" : "C","GG" : "G",
       "GC" : "T", "GT" : "A", "CA" : "A", "CG" : "T", "CC" : "C", "CT" : "G",
       "TA" : "G", "TG" : "A", "TC" : "G","TT" : "T"}

while True:
    if len(dna)==1:
        break
    chk_dna=dna[-2]+dna[-1]
    if chk_dna in dic_dna:
        del dna[-2:]
        dna.append(dic_dna.get(chk_dna))
print(*dna)