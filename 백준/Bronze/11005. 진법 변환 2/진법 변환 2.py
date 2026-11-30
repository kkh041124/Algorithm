n, b = map(int, input().split())

result = []
while n > 0:
    r = n % b
    if r < 10:
        result.append(str(r))
    else:
        result.append(chr(r - 10 + ord('A')))
    n //= b

print(''.join(result[::-1]))