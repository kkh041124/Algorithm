while True:
    n = int(input())
    factor = []
    if n < 0:
        break
    for i in range(1, n):
        if n%i==0:
            factor.append(i)
    if sum(factor)==n:
        print(n,"=", " + ".join(map(str, factor)))
    else:
        print(f"{n} is NOT perfect.")