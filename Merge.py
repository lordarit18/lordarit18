purchase=int(input('Enter your purchase amount:'))
member=input('Enter your member type(premium/regular):')

if purchase<=1000:
    discount=0
elif purchase<=5000:
    if member.lower()=='premium':
        discount=purchase*0.10
    else:
        discount=0.05
else:
    if member.lower()=='premium':
        discount=purchase*0.20
    else:
        discount=purchase*0.10

Final_amount=purchase-discount
if Final_amount>10000:
    delivery=0
else:
    delivery=100

print('Final amount is=', Final_amount+delivery)