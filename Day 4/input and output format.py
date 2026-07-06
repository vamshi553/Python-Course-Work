Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
nzme = input()
nzme = input()
vamshi
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    vamshi
NameError: name 'vamshi' is not defined
name = input()
vamshi
name
'vamshi'
age = input("enter your age:")
enter your age:21
age
'21'
age = int(input("enter your age:"))
enter your age:22
age
22
cgpa = float(input())
7.9
adarsh,vamshi,raju,rohit
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    adarsh,vamshi,raju,rohit
NameError: name 'adarsh' is not defined
name = input("enter the names:").split()
enter the names:adarsh,vamshi,raju,rohit
name
['adarsh,vamshi,raju,rohit']
name = input("enter the names:").split(',')
enter the names:adarsh,vamshi,raju,rohit
name
['adarsh', 'vamshi', 'raju', 'rohit']
name = tuple(input("enter the names:").split())
enter the names:adarsh vamshi shashank player
names
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    names
NameError: name 'names' is not defined. Did you mean: 'name'?
name
('adarsh', 'vamshi', 'shashank', 'player')
name = set(input("enter the names:").split())
enter the names:shashank vamshi adarsh player
name
{'shashank', 'vamshi', 'player', 'adarsh'}
name = list(map(input("enter the names:").split()))
enter the names:shashank vamshi adarsh player
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    name = list(map(input("enter the names:").split()))
TypeError: map() must have at least two arguments.
KeyboardInterrupt
name = list(map(int,input("enter the names:").split()))
enter the names:shashank vamshi adarsh player
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    name = list(map(int,input("enter the names:").split()))
ValueError: invalid literal for int() with base 10: 'shashank'
name = list(map(int,input("enter the names:").split()))
enter the names:22 11 22  343
name
[22, 11, 22, 343]
name = tuple(map(int,input("enter the names:").split()))
enter the names:22 11 22  343
name
(22, 11, 22, 343)
name = set(map(int,input("enter the names:").split()))
enter the names:22 11 22  343
name
{11, 22, 343}
cgpa = set(map(float,input("enter the names:").split()))
enter the names:22 11 22  343
cgpa
{11.0, 22.0, 343.0}
cgpa = set(map(float,input("enter the cgpa:").split()))
enter the cgpa:6.654.476 2542
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    cgpa = set(map(float,input("enter the cgpa:").split()))
ValueError: could not convert string to float: '6.654.476'
cgpa = set(map(float,input("enter the cgpa:").split()))
enter the cgpa:2.2 3.4 5.3563 
cgpa
{2.2, 3.4, 5.3563}
a = eval(input())
list
type(a)
<class 'type'>
a = eval(input())
vamshi
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a = eval(input())
  File "<string>", line 1, in <module>
    __import__('idlelib.run').run.main(True)
NameError: name 'vamshi' is not defined
a = eval(input())
v a m sh i
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a = eval(input())
  File "<string>", line 1
    v a m sh i
      ^
SyntaxError: invalid syntax
a = eval(input())
1 2 3 4
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a = eval(input())
  File "<string>", line 1
    1 2 3 4
      ^
SyntaxError: invalid syntax
a = eval(input().split())
1 2 34 5
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a = eval(input().split())
TypeError: eval() arg 1 must be a string, bytes or code object
a = eval(input("enter the value:"))
enter the value:"vamshi"
type(a)
<class 'str'>
a = eval(input("enter the value:"))
enter the value:{1:2, 2:1}
\
type(a)
<class 'dict'>
a = eval(input("enter the value:"))
enter the value:1,2,3,4
>>> type(a)
<class 'tuple'>
>>> username,password = input("Enter the username & password:").split())
SyntaxError: unmatched ')'
>>> username,password = input("Enter the username & password:").split()
Enter the username & password:abc abc023
>>> username
'abc'
>>> password
'abc023'
>>> a,b,c = list(map(int,input().split()))
5 6 8
>>> a
5
>>> b
6
>>> c
8
>>> a="python"
>>> b=15
>>> c73.87
SyntaxError: invalid syntax
>>> c=376.8
>>> print(a,b,c)
python 15 376.8
>>> print('a =','b =','c =',a,b,c)
a = b = c = python 15 376.8
>>> print('a =',a,'b =',b,'c =',c)
a = python b = 15 c = 376.8
>>> print('a =',a,'b =',b,'c =',c, sep='')
a =pythonb =15c =376.8
>>> print('a =',a,'b =',b,'c =',c,end='@')
a = python b = 15 c = 376.8@
>>> print('a =',a,'b =',b,'c =',c,sep='\n')
a =\
python
b =
15
c =
376.8
>>> print('a =',a,'b =',b,'c =',c, sep'\t')
SyntaxError: invalid syntax
>>> print('a =',a,'b =',b,'c =',c,sep='\t')
a =	python	b =	15	c =	376.8
>>> print(f'a={a} b={b} c={c}')
a=python b=15 c=376.8
