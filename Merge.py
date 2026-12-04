#Code here
def is_even(num):
    if type(num)==int:
        if num%2==0:
            return 'even'
        else:
            return 'odd'
    else:
        return 'pagal hai kya?'

    for i in range(1,11):
        x=is_even(i)
        print(x)

    print(type._doc_)
