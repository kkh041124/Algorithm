x=int(input())
n=int(input())
q=0
for i  in range(n):
  a,b=map(int, input().split())
  p=a*b  # All N sum?
  q += p
if q==x:
  print("Yes")
else:
  print("No")