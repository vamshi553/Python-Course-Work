'''
for var in seq:
    stmsts
seq: str,list,tuple,set,dict,range()

s='python programming'
for ch in s:
    print(ch)


products = ['laptop','mouse','key board','charger']
for product in products:
    print(product)
    

products = ('laptop','mouse','key board','charger')
for product in products:
    print(product)


s={'python','mysql','c++','java'}
for i in s:
    print(i)

d={'pen':10,'book':50,'bag':2000,'pencil':5}
for i in d:
    print(i,d[i])
 

range (start,stop+1,step)=(0,n,

for i in range(1,40,2):
    print(i)

s = 'java programming'
for i in range (len(s)):
    print(i,s[i])


products = ['laptop','mouse','keyboard','charger']
for i in range (len(products)):
    print(i,products[i])

s = 'python programming'
for i in enumerate(s):
    print(i[0],i[1])


d = {'pen':10,'book':50,'bag':2000,'pencil':5}
for i in enumerate(d):
    print(i)

for i in range(10):
    if i == 5:
        break
    print(i)

for i in range(20):
    if i == 15:
        continue
    print(i)


for i in range(1,11):
    pass
    print(i)
'''
pin=1234
for i in range(5):
    epin= int(input("enter  the pin:"))
    if pin == epin:
        print("unlock the phone")
        break
    else:
        print("incorrect password, try again")
else:
    print("try again after 60 seconds")

























    
