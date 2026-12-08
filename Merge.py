#Code here
principal=float(input('Enter principal amount:'))
rate=float(input('Enter rate of interest:'))
time=float(input('Enter time:'))

si=(principal*rate*time)/100
amount=principal+si

print('Simple Interest=', si)
print('Amount=', amount)