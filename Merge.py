s=input('Enter a string:')
L=[]
for i in s:
    L.append(i[0:].upper()+i[1:].lower())
print(" ".join(L))