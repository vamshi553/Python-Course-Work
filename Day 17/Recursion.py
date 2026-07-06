'''
def sumofn(n):
    if n==0:
        return 0
    return n+sumofn(n-1)
n=int(input("Enter the n: "))
print(sumofn(n))



def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)
n=int(input("Enter the n: "))
print(factorial(n))



def sumofdigits(n):
    if n==0:
        return 0
    return n%10+sumofdigits(n//10)
n=int(input("Enter the n: "))
print(sumofdigits(n))


def power(base,pow):
    if pow==0:
        return 1
    return base * power(base,pow-1)
print(power(2,2))
print(power(2,4))
print(power(3,4))



def pattern(s,ind):
    if len(s)+1== ind:
        return
    print(s[:ind])
    pattern(s,ind+1)
pattern("Python Programming",1)



def pattern(s,ind,w):
    if ind==len(s)-w+1:
        return
    print(s[ind:ind+w])
    pattern(s,ind+1,w)
pattern("Programming",0,4)



l=[]
for i in range(1,11):
    l.append(i)
print(l)

res=[i for i in range(1,11)]
print(res)



l=[1,2,3,4,5,6,7]
res1=[]
for i in l:
    res1.append(i*i)
res2=[i*i for i in l]
print(res1,res2)


s="Vamshinani"
res=[i for i in s if i in "aeiouAEIOU"]
print(res)


s=[2,3,4,56,78,95,98,57,48,27,72,69]
res=[i if i%2==0 else 0 for i in s]
print(res)



print([j for i in range(5) for j in range(1,4)])



print([[j for j in range(1,4)] for i in range(5)])
'''


print({i:i**2 for i in range(1,11)})






















