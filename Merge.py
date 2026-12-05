#Code here
units=int(input('Enter electricity units:'))

if units<=100:
    bill=units*5
elif units<=200:
    bill=100*5+(units-100)*7
elif units<=300:
    bill=100*5+100*7+(units-200)*10
else:
    bill=100*5+100*7+100*10+(units-300)*15
if bill>3000:
    surcharge=bill*0.05
    bill=bill+surcharge

    senior=input('Are you a senior citien?(yes/no):')

    if senior.lower()=='yes':
        discount=bill*0.10
        bill=bill-discount
        print('Senior citizen bill applied')

print('Final Bill=', bill)