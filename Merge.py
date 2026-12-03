#Code here
#case 1-if the file is not present
f=open('sample.txt', 'w')
f.write('hello world')
f.close()
#Write multiple line strings
f=open('sample1.txt','w')
f.write('hello world')
f.write('\nHow are you?')
f.close()

#case-2 if the file is already present
f=open('sample.txt', 'w')
f.write('SRK')
f.close()
#How exactly open() works?

#Problem with w mode
#introduction append mode
f=open('/context/sample1.txt', 'a')
f.write('\nI am fine')
f.close

#Write lines
L=['hello world\n', 'How are you?\n', 'I am fine\n']
f=open('conntext/temp/sample1.txt', 'a')
f.writelines(L)
f.close()