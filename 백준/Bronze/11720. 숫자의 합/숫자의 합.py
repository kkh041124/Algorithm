N=int(input())
sum_x=int(input())
num_list=[]
a=sum_x//10**(N-1)
a_list=[a]
for i in range(N):
  a=sum_x//10**(N-i-1)
  a_list.append(a)
  if a>=10:
    b=a-10*a_list[i]
  else:
    b=a
  num_list.append(b)
sum_list = list(map(int, num_list))
print(sum(sum_list))