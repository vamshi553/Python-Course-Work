'''
def display():
    n=10
    def inner():
        nonlocal n
        n+=10
        print("Inner function: ",n)
    inner(n)
    print("Outer function:",n)
display()


def display():
    course='java fullstack'
    print("Starting:",course)

    def change():
        nonlocal course
        course="Python FullStack"
        print("Updated:",course)
    change()

    print("Final course:",course)
display()


s='python'
len=10
print(len)


#int float complex str tuple bool -> immutable -> values
#list set dict ->mutable -> references

def update(n):
    n+=10
    print("Inside:",n)

n=10
update(n)
print("Outside:",n)


def update(n):
    n+=10
    print("Inside:",n)

n=10.4
update(n)
print("Outside:",n)

def update(n):
    n+=10
    print("Inside:",n)

n=(10+7j)
update(n)
print("Outside:",n)


def update(n):
    n=n.upper()
    print("Inside:",n)

n="python programming"
update(n)
print("Outside:",n)

def update(n):
    n+=[4,5]
    print("Inside:",n)

n=[1,2,3]
update(n)
print("Outside:",n)

def update(n):
    n+=(4,5)
    print("Inside:",n)

n=(1,2,3)
update(n)
print("Outside:",n)

def update(n):
    n=n.update({4,5})
    print("Inside:",n)

n={1,2,3}
update(n)
print("Outside:",n)



def update(n):
    n=True
    print("Inside:",n)

n=False
update(n)
print("Outside:",n


def display(num):
    if num>10:
        return
    display(num+1)
    print(num)

display(1)
'''
def display(s,ind):
    if ind==len(s):
        return
    print(s[ind])
    display(s,ind+1)
display("Python Programming",0)
    

































