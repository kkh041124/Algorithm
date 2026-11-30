arr=[]
while True:
    n,h,w=input().split()
    h=int(h)
    w=int(w)
    if n=="#" and h==0 and w==0:
        break
    arr.append([n,h,w])
for i in range(len(arr)):
    if arr[i][1]>17 or arr[i][2]>=80:
        print(arr[i][0],"Senior")
    else:
        print(arr[i][0],"Junior")