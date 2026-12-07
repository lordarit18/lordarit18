#Code here
sum=0
count=0

while True:
    num=int(input('Enter the number:'))
    if num==0:
        break
    sum=sum+num
    count=count+1

print('Sum=', sum)
print('avg=', sum/count)
