Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s=set()
s={1,2,3,4,55,55}
s
{1, 2, 3, 4, 55}
s={23,45,36,21}
s
{45, 36, 21, 23}
36 in s
True
21 in s
True
33 not in s
True
s=set()
s.add(1)
s
{1}
s.add(1)
s.add(2.34)
s.add(2+3j)
s.add((1,2,3))
s.add(True)
a.add("vamshi")
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a.add("vamshi")
NameError: name 'a' is not defined
s.add("vamshi")
s
{1, 2.34, (2+3j), (1, 2, 3), 'vamshi'}
hash(1)
1
hash(2.34)
783986623132655618
hash(2+3j)
3000011
hash("nani")
5745829259907785620


girls={'adarsh','kavitha','sreeja','ammulu'}
boys={'vamshi','sairam','nani','ravi'}
toppers={'adarsh','palyer','srinath','amol'}
girls | boys
{'ammulu', 'ravi', 'sairam', 'adarsh', 'vamshi', 'nani', 'sreeja', 'kavitha'}
girls & boys
set()
girls & toppers
{'adarsh'}
boys - toppers
{'ravi', 'sairam', 'nani', 'vamshi'}
girls ^ toppers
{'amol', 'srinath', 'ammulu', 'palyer', 'sreeja', 'kavitha'}
{'adarsh'}>= girls
False
a={1,2,3,4,5,6}
{1,2}<=a
True
{1,2,10}<=a
False
{1,2,3,4,5,6,7,8,9}>=a
True
girls
{'adarsh', 'sreeja', 'ammulu', 'kavitha'}
boys
{'ravi', 'sairam', 'nani', 'vamshi'}
girls.isdisjoint(boys)
True
boys.isdisjoint(toppers)
True
girls.union(boys)
{'ammulu', 'ravi', 'sairam', 'adarsh', 'vamshi', 'nani', 'sreeja', 'kavitha'}
boys
{'ravi', 'sairam', 'nani', 'vamshi'}
boys.add('anil')
boys
{'anil', 'ravi', 'sairam', 'vamshi', 'nani'}
boys.update('nani','ruthwik')
boys
{'anil', 'i', 'a', 'h', 'ravi', 'sairam', 'vamshi', 'u', 't', 'r', 'nani', 'n', 'k', 'w'}
boys.update({'nani','ruthwik'})
boys
{'anil', 'i', 'a', 'h', 'ravi', 'sairam', 'ruthwik', 'vamshi', 'u', 't', 'r', 'nani', 'n', 'k', 'w'}
boys
{'anil', 'i', 'a', 'h', 'ravi', 'sairam', 'ruthwik', 'vamshi', 'u', 't', 'r', 'nani', 'n', 'k', 'w'}
boys={'vamshi','sairam','nani','ravi'}
boys
{'ravi', 'sairam', 'nani', 'vamshi'}
boys.update({'nani','ruthwik'})
>>> boys
{'nani', 'ravi', 'sairam', 'ruthwik', 'vamshi'}
>>> boys.pop()
'nani'
>>> boys.pop()
'ravi'
>>> boys.remove('vamshi')
>>> boys.discard()
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    boys.discard()
TypeError: set.discard() takes exactly one argument (0 given)
>>> boys.discard('vamshi')
>>> girls.clear()
>>> girlss
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    girlss
NameError: name 'girlss' is not defined. Did you mean: 'girls'?
>>> girls
set()
>>> boys={'nani', 'ravi', 'sairam', 'ruthwik', 'vamshi'}
>>> boys.sorted()
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    boys.sorted()
AttributeError: 'set' object has no attribute 'sorted'
>>> sorted(boys)
['nani', 'ravi', 'ruthwik', 'sairam', 'vamshi']
>>> max(boys)
'vamshi'
>>> min(boys)
'nani'
>>> len(boys)
5
>>> f=frozenset({1,2,3,4,5,5})
>>> f
frozenset({1, 2, 3, 4, 5})
>>> len(f)
5
>>> max(f)
5
>>> min(f)
1
>>> sum(f)
15
