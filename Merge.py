#Code here
m1=int(input('Enter marks in Subject 1:'))
m2=int(input('Enter marks in Subject 2:'))
m3=int(input('Enter marks in Subject 3:'))
m4=int(input('Enter marks in Subject 4:'))
m5=int(input('Enter marks in Subject 5:'))

attendance=float(input('Enter attendance percentage:'))

total=m1+m2+m3+m4+m5
percentage=total/5

if m1<40 and m2<40 and m3<40 and m4<40 and m5<40:
    print('Result:Fail')
else:
    if percentage >=90:
        grade='A'
    elif percentage>=75:
        grade='B'
    elif percentage>=60:
        grade='C'
    else:
        garde='D'

    print('Result:Pass')
    print('Percentage:', percentage)
    print('Grade=', grade)

    if percentage>=75:
        if attendance>=85:
            print('Scholarship:Eligible')
        else:
            print('Scholarship Not eligible')