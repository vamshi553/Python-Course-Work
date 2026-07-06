'''
What is a Function ?
A function is a block of organized, reusable code that performs a specific task.


def iseven(num):
    if num%2==0:
        return "Even Number"
    else:
        return "Odd Number"
print(iseven(14))
print(iseven(11))
print(iseven(22))
print(iseven(25))



def isprime(num):
    for i in range(2,num):
        if num%i==0:
            return f"{num} - Not a prime number"
    return f"{num} - Prime Number"
print(isprime(5))
print(isprime(3))
print(isprime(22))



def isprime(num):
    for num in range(2,num+1):
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num,end=' ')
isprime(51)



def Factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    print(f"Factorial of {n}: {fact}")
Factorial(6)
Factorial(7)
Factorial(8)



def display(name,email):
    print('name:',name)
    print('email:',email)
display('madhav','madhav@gmail.com')
display('bharath@gmail.com','bharath')


def display(name,email):
    print('name:',name)
    print('email:',email)
display(name='madhav',email='madhav@gmail.com')
display(email='bharath@gmail.com',name='bharath')


def display(name,email='',password=''):
    print('name:',name)
    print('email:',email)
display('madhav','madhav@gmail.com')
display('bharath@gmail.com')



def display(*num):
    print('nums:', num)
   
display(1,)
display(1,2,3,4,)
display(6,7,9)
'''

def display(**nums):
    print('num:',nums)
    
display(v1=1)
display(v2=3,v3=6,v5=7)
display(v1=2,v2=4)















