'''
import random
#random seed(10)
print(random.random())
print(random.randint(12,20))
print(random.uniform(12,20))

l=['java','c++','c','python','html']
print(random.choice(l))
print(random.choices(l,k=3))

print(l)
random.shuffle(l)
print(l)



import random

name=input("Enter the Name:")
spe_char=['!','@','#','$','%','^','&','*']
sample1=random.choices(name,k=4)+random.choices(spe_char,k=2)
sample2=(''.join(sample1)).title()
print(sample2+str(random.randint(1111,9999)))


from datetime import date, time, datetime, timedelta

d=date.today()
print(d)
print(d.day)
print(d.month)
print(d.year)
print(d.weekday())
print(d.isoweekday())


from datetime import date, time, datetime, timedelta

d=date(2026,12,28)
print(d)



from datetime import date, time, datetime, timedelta

d=time(23,54,20)
print(d)


from datetime import date, time, datetime, timedelta

d=datetime.now()

print(d)
print(d.day)
print(d.month)
print(d.year)
print(d.weekday())
print(d.isoweekday())
print(d.hour)
print(d.minute)
print(d.second)


from datetime import date, time, datetime, timedelta

d=datetime.now()

print(d.strftime('%d/%m/%y'))
print(d.strftime('%d/%m/%Y  %H:%M:%S'))
print(d.strftime('%d/%m/%Y  %I:%M:%S  %p'))
print(d.strftime('%d/%m/%Y  %I:%M:%S  %p'))
print(d.strftime('%d %b %Y  %I:%M:%S  %p'))
print(d.strftime('%d %B %Y  %I:%M:%S  %p'))
print(d.strftime('%a, %d %B %Y  %I:%M:%S  %p'))
print(d.strftime('%A, %d %B %Y  %I:%M:%S  %p'))


from datetime import date, time, datetime, timedelta

d=datetime.now()

d7=d+timedelta(days=60)
print(d7)
h2=d+timedelta(hours=2)
print(h2)
m15=d+timedelta(minutes=15)
print(m15)
s15=d+timedelta(seconds=15)
print(s15)


from itertools import combinations,permutations

res1=list(combinations('abc',2))
res2=list(permutations('abc',2))

print([''.join(i) for i in res1])
print([''.join(i) for i in res2])


from collections import Counter,defaultdict,deque

s="Python programming"
l=[1,2,3,4,5,5,6,7,78,6,4,3,44,5,6,7,8]
print(Counter(s))
print(Counter(l))



from collections import defaultdict,deque

s="Python programming"
l=[1,2,3,4,5,5,6,7,78,6,4,3,44,5,6,7,8]
d=defaultdict(int)
for i in s:
    d[i]+=1

print(d)

'''
from collections import deque
d = deque([])
d.append(10)
d.append(20)
d.append(30)
d.popleft()
d.popleft()
print(d)

















