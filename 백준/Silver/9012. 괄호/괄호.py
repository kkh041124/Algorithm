n = int(input())

for i in range(n):
    a = input()
    list = []

    for j in a:
        if j == '(':
            list.append('(')
        elif j == ')':
            if len(list) == 0:
                list.append(')')
                break
            else:
                list.pop()

    if len(list) != 0:
        print('NO')
    else:
        print('YES')