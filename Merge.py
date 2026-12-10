num=int(input('Enter a number:'))
start=2
sum=' '
for i in range(2,num+1):
    if i<num-1:
        print(start, end='+')
    else:
        print(start)
sum=sum+start
start=start*10+2
print(sum)
print(start)





    
