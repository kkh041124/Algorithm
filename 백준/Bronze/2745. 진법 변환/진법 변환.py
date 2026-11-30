n, b = input().split()
b=int(b)

sum = 0


for digit in range(len(n)):
    if n[-1-digit].isdigit():
        sum += (b**digit)*int(n[-1-digit])
    else:
        sum +=(b**digit)*(ord(n[-1-digit])-ord("A")+10)
print(sum)