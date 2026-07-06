Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
l=[]
l=list()
l=[1,2,3,4,5,66,66]
l
[1, 2, 3, 4, 5, 66, 66]
type(l)
<class 'list'>
id(l)
1923363959360
l.append(41)
l
[1, 2, 3, 4, 5, 66, 66, 41]
id(l)
1923363959360
l=(1,"str",2.3,{1,2,3},(2,3),False,(1:2,2:3,3:4))
SyntaxError: invalid syntax
l=(1,"str",[1,23],3+7j,(1,2,3),{1,2,3},{1:1,2:2},False)
l
(1, 'str', [1, 23], (3+7j), (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False)
id(l)
1923363438768
l.append(False)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    l.append(False)
AttributeError: 'tuple' object has no attribute 'append'
l.append(True)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    l.append(True)
AttributeError: 'tuple' object has no attribute 'append'
type(l)
<class 'tuple'>
l=list(tuple)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    l=list(tuple)
TypeError: 'type' object is not iterable
L=list(l)
L
[1, 'str', [1, 23], (3+7j), (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False]
L.append(True)
l
(1, 'str', [1, 23], (3+7j), (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False)
L
[1, 'str', [1, 23], (3+7j), (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False, True]
boys=['vamshi','bharath','adarsh','player']
boys=
SyntaxError: invalid syntax
boys
['vamshi', 'bharath', 'adarsh', 'player']
names=['nani','matha','waste','player']
names
['nani', 'matha', 'waste', 'player']
boys+names
['vamshi', 'bharath', 'adarsh', 'player', 'nani', 'matha', 'waste', 'player']
boys*6
['vamshi', 'bharath', 'adarsh', 'player', 'vamshi', 'bharath', 'adarsh', 'player', 'vamshi', 'bharath', 'adarsh', 'player', 'vamshi', 'bharath', 'adarsh', 'player', 'vamshi', 'bharath', 'adarsh', 'player', 'vamshi', 'bharath', 'adarsh', 'player']
names
['nani', 'matha', 'waste', 'player']
name[0]
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    name[0]
NameError: name 'name' is not defined. Did you mean: 'names'?
names[0]
'nani'
names[1]
'matha'
names[3]
'player'
names[-1]
'player'
names[-4]
'nani'
names[::2]
['nani', 'waste']
names[1::2]
['matha', 'player']
names[::-1]
['player', 'waste', 'matha', 'nani']
names[1:4]
['matha', 'waste', 'player']
'nani' in names
True
'adarsh' in names
False
'matha' in names
True
names[-1:-1]
[]
names[-1:-4]
[]
names[-1:-4:-1]
['player', 'waste', 'matha']
sorted(names)
['matha', 'nani', 'player', 'waste']
sorted(names,reverse=True)
['waste', 'player', 'nani', 'matha']
max(names)
'waste'
min(names)
'matha'
len(names)
4
na,es
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    na,es
NameError: name 'na' is not defined
names
['nani', 'matha', 'waste', 'player']
names[2]="adarsh"
names
['nani', 'matha', 'adarsh', 'player']
names.append("vamshinani")
names
['nani', 'matha', 'adarsh', 'player', 'vamshinani']
names.append("ravi")
names
['nani', 'matha', 'adarsh', 'player', 'vamshinani', 'ravi']
names.insert(3,'waste')
names
['nani', 'matha', 'adarsh', 'waste', 'player', 'vamshinani', 'ravi']
names.extend("srinath", "jp","amol")
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    names.extend("srinath", "jp","amol")
TypeError: list.extend() takes exactly one argument (3 given)
names.extend('srinath jp amol')
names
['nani', 'matha', 'adarsh', 'waste', 'player', 'vamshinani', 'ravi', 's', 'r', 'i', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o', 'l']
names.pop()
'l'
names.pop(9)
'i'
names.remove("waste")
names
['nani', 'matha', 'adarsh', 'player', 'vamshinani', 'ravi', 's', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o']
del names(vamshi)
SyntaxError: cannot delete function call
del names[2]
names
['nani', 'matha', 'player', 'vamshinani', 'ravi', 's', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o']
names.extend(["srinath","jp","amol"])
names
['nani', 'matha', 'player', 'vamshinani', 'ravi', 's', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o', 'srinath', 'jp', 'amol']
names.remove('s', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o')
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    names.remove('s', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o')
TypeError: list.remove() takes exactly one argument (13 given)
names.remove(['s', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o'])
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    names.remove(['s', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o'])
ValueError: list.remove(x): x not in list
names
['nani', 'matha', 'player', 'vamshinani', 'ravi', 's', 'r', 'n', 'a', 't', 'h', ' ', 'j', 'p', ' ', 'a', 'm', 'o', 'srinath', 'jp', 'amol']
names.clear()
l=[1,2,3,4,5,6,7,8,9,0]
l.index[2]
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    l.index[2]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> l.index(2)
1
>>> l.index(3)
2
>>> l.count(2)
1
>>> l.append(9)
>>> l
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9]
>>> m=l.copy()
>>> m
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9]
>>> l
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9]
>>> id(m)
1923319000960
>>> id(l)
1923364058176
>>> m.append(10)
>>> m
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9, 10]
>>> l
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9]
>>> l.append(11)
>>> l
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9, 11]
>>> m
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 9, 10]
>>> m.reverse()
>>> m
[10, 9, 0, 9, 8, 7, 6, 5, 4, 3, 2, 1]
>>> sum(m)
64
>>> any(1,2,3,0,0,00)
Traceback (most recent call last):
  File "<pyshell#98>", line 1, in <module>
    any(1,2,3,0,0,00)
TypeError: any() takes exactly one argument (6 given)
>>> any([1,2,3,0,0,00,])
True
>>> any([0,0,0])
False
>>> all([1,2,3])
True
