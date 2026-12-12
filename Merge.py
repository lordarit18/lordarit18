s='PyNaTive'
lower=' '
upper=' '

for i in s:
    if i.islower():
        lower=lower+i
    else:
        upper=upper+i

print(upper+lower)

    