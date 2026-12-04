#Code here
n=int(input('Enter a number:'))
if n>0:
    print('Positive Number')

    if n%2==0:
        print('Even Number')

        if n%4==0:
            print('Divisible by 4')
        else:
            print('not divisible by 4')
    else:
        print('Odd number')

        if n%3==0:
            print('Divisible by 3')
        else:
            print('Not divisible by 3')

elif n<0:
    print('Negative Number')

    if n%2==0:
        print('Even Number')
    else:
        print('Odd number')

else:
    print('Zero')


