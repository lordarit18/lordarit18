def is_even(num):
    if type(num)==int:
        if num%2==0:
            return 'even'
        else:
            return 'odd'
    else:
        'Typewe correct'


    for i in range(1,11):
        x=is_even(i)
        print(x)

    print(type._doc_)

    is_even('hello')

    def power(a=1,b=1):
        return a**b
    power()

    power(2,3)

    power(b=3,a=2)

    def multiply(*kwargs):
        product=1

        for i in *kwargs:
            product=product*i
        print(kwargs)
        return product
    multiply(1,2,3,4,5,6,7,8,9,10,11,12)

    def display(**salman)
        for (key,value) in salman.items():
            print(key,'-',value)
    display(india='delhi',srilanka='colombo',nepal='kathmandu')
    

        