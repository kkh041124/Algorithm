from datetime import *
today=list(map(int,input().split()))
goday=list(map(int,input().split()))

if today[0]+1000<goday[0]:
    print("gg")
elif today[0]+1000==goday[0] and (today[1],today[2])<=(goday[1],goday[2]):
    print("gg")
else:
    today=date(*today)
    goday=date(*goday)
    print("D-"+str(goday.toordinal()-today.toordinal()))