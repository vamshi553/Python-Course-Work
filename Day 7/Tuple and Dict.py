Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
t=tuple()
type(t)
<class 'tuple'>
t=(1,2,3,4,5)
t
(1, 2, 3, 4, 5)
t(1)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    t(1)
TypeError: 'tuple' object is not callable
t[2]
3
t[1]
2
t1=(6,7,8,9)
s=t+t1
s
(1, 2, 3, 4, 5, 6, 7, 8, 9)
t=(1)
t
1
t=(1,)
t
(1,)
t*3
(1, 1, 1)
t=(1, 2, 3, 4, 5, 6, 7, 8, 9)(1, 1, 1)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    t=(1, 2, 3, 4, 5, 6, 7, 8, 9)(1, 1, 1)
TypeError: 'tuple' object is not callable
t*2
(1, 1)
t=(1, 2, 3, 4, 5, 6, 7, 8, 9)
t*3
(1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9)
t[2]
3
t[7]
8
t[11]
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    t[11]
IndexError: tuple index out of range
t[-3]
7
max(t)
9
min(t)
1
t[::-1]
(9, 8, 7, 6, 5, 4, 3, 2, 1)
t[6:9]
(7, 8, 9)
t[:54]
(1, 2, 3, 4, 5, 6, 7, 8, 9)
t[:7]
(1, 2, 3, 4, 5, 6, 7)
t[-1:-5:-1]
(9, 8, 7, 6)
5 in t
True
9 in t
True
11 in t
False
2not in
SyntaxError: invalid syntax
2 not in t
False
t.index(3)
2
t.count(2)
1
sorted(t)
[1, 2, 3, 4, 5, 6, 7, 8, 9]
sum(t)
45
len(t)
9
any((1))
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    any((1))
TypeError: 'int' object is not iterable
any((1,))
True
any((1,2,3,4,5,6,7,8,9))
True
a,b,c=(1,2,3)
a
1
b
2
c
3
(w,x,y)=a
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    (w,x,y)=a
TypeError: cannot unpack non-iterable int object
t=(1,1.2,"str",[1,2,3],(1,2,3),{1,2,3},{1:1,2:2},False,None)
t
(1, 1.2, 'str', [1, 2, 3], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False, None)
t[0]
1
t[3].append(41)
t
(1, 1.2, 'str', [1, 2, 3, 41], (1, 2, 3), {1, 2, 3}, {1: 1, 2: 2}, False, None)
d={1:2,2:3,4:5,6:7}
d
{1: 2, 2: 3, 4: 5, 6: 7}
d[1]="int"
d[12.3]
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    d[12.3]
KeyError: 12.3
d[12.3]="float"
d["string"]='str'
\
d[(1,2,3)]='list'
d[[1,2,3]]='tuple'
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    d[[1,2,3]]='tuple'
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
d[{1,23,3}]="set"
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    d[{1,23,3}]="set"
TypeError: cannot use 'set' as a dict key (unhashable type: 'set')
d[2+3j]="complex
SyntaxError: unterminated string literal (detected at line 1)
d
{1: 'int', 2: 3, 4: 5, 6: 7, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list'}
d[1]=1
d[2]=12.4
d[3]="str"
d[4]=[1,2,3]
d[5]=(1,2,3)
d[6]={1,2,3}
d[7]={1:2,3:4}
d[8]=2j+9
d[9]=True
d[10]=None
d
{1: 1, 2: 12.4, 4: [1, 2, 3], 6: {1, 2, 3}, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list', 3: 'str', 5: (1, 2, 3), 7: {1: 2, 3: 4}, 8: (9+2j), 9: True, 10: None}
>>> d[4]
[1, 2, 3]
>>> d[10]
>>> d[9]
True
>>> d.get(30,"key is not there")
'key is not there'
>>> d[30]
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    d[30]
KeyError: 30
>>> d.get[30]
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    d.get[30]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> d.get(30)
>>> id(d)
2665124084992
>>> d[5]=60
>>> d
{1: 1, 2: 12.4, 4: [1, 2, 3], 6: {1, 2, 3}, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list', 3: 'str', 5: 60, 7: {1: 2, 3: 4}, 8: (9+2j), 9: True, 10: None}
>>> d.update(6:7,11:5)
SyntaxError: invalid syntax
>>> d.update{(6:7,11:5)}
SyntaxError: invalid syntax
>>> d.update({6:7,11:5})
>>> d
{1: 1, 2: 12.4, 4: [1, 2, 3], 6: 7, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list', 3: 'str', 5: 60, 7: {1: 2, 3: 4}, 8: (9+2j), 9: True, 10: None, 11: 5}
>>> del d[5]
>>> d.clear[]
SyntaxError: invalid syntax
>>> d.clear()
>>> d
{}
>>> KeyboardInterrupt
>>> KeyboardInterrupt
>>> d={1: 1, 2: 12.4, 4: [1, 2, 3], 6: 7, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list', 3: 'str', 5: 60, 7: {1: 2, 3: 4}, 8: (9+2j), 9: True, 10: None, 11: 5}
>>> d
{1: 1, 2: 12.4, 4: [1, 2, 3], 6: 7, 12.3: 'float', 'string': 'str', (1, 2, 3): 'list', 3: 'str', 5: 60, 7: {1: 2, 3: 4}, 8: (9+2j), 9: True, 10: None, 11: 5}
>>> d.keys()
dict_keys([1, 2, 4, 6, 12.3, 'string', (1, 2, 3), 3, 5, 7, 8, 9, 10, 11])
>>> d.items()
dict_items([(1, 1), (2, 12.4), (4, [1, 2, 3]), (6, 7), (12.3, 'float'), ('string', 'str'), ((1, 2, 3), 'list'), (3, 'str'), (5, 60), (7, {1: 2, 3: 4}), (8, (9+2j)), (9, True), (10, None), (11, 5)])
