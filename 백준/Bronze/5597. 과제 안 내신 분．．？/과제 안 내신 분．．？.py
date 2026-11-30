allst=list(range(1,31))
st=[]
for i in range(28):
    st.append(int(input()))
s1=set(allst)
s2=set(st)
nst=s1-s2
print(min(nst),'\n',max(nst),sep='')
