croatia_alp = ["c=", "c-", "d-", "lj", "nj", "s=", "z="]

n = input()
cnt = 0 
for i in range(len(n)):
    if n[i] in "cdlzns":
        if n[i:i+2] in croatia_alp:
            continue
        elif n[i:i+3] == "dz=":
            continue
        cnt += 1
    else:
        cnt += 1
print(cnt)