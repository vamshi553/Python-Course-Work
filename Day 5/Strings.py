Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s=''
s=""
s='python programming'
fname='sai'
lname='ram'
fname+lname
'sairam'
s='python'
s*10
'pythonpythonpythonpythonpythonpythonpythonpythonpythonpython'
'*'*20
'********************'
'-'*25
'-------------------------'
s='vamshi krishna adarsh player'
s[0]
'v'
s[5]
'i'
s[11]
'h'
s[7]
'k'
s[-1]
'r'
s[-6]
'p'
s[-17]
'h'
s[:5]
'vamsh'
s[:7]
'vamshi '
s[7:14]
'krishna'
s[15:21]
'adarsh'
s[26:]
'er'
\
s[22:]
'player'
s[21:]
' player'
s[15:]
'adarsh player'
s[::1]
'vamshi krishna adarsh player'
s[::-1]
'reyalp hsrada anhsirk ihsmav'
s[-6]
'p'
s[-6:]
'player'
s[-1:-6:1]
''
s[-7:-6:1]
' '
s[-9:-1:1]
'sh playe'
s[1::2]
'asikihaaas lyr'
vamshi in s
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    vamshi in s
NameError: name 'vamshi' is not defined
'vamshi' in s
True
len(s)
28
ord("v")
118
ord("p")
112
chr(40)
'('
chr(10)
'\n'
sorted(s)
[' ', ' ', ' ', 'a', 'a', 'a', 'a', 'a', 'd', 'e', 'h', 'h', 'h', 'i', 'i', 'k', 'l', 'm', 'n', 'p', 'r', 'r', 'r', 's', 's', 's', 'v', 'y']
min(s)
' '
max(s)
'y'
s=vamshi
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    s=vamshi
NameError: name 'vamshi' is not defined
s='vamshi'
min(s)
'a'
s='vamshi krishna adarsh player'
s.upper()
'VAMSHI KRISHNA ADARSH PLAYER'
s.lower()
'vamshi krishna adarsh player'
s.swapcase()
'VAMSHI KRISHNA ADARSH PLAYER'
s.swapcase()
'VAMSHI KRISHNA ADARSH PLAYER'
s.capitalize()
'Vamshi krishna adarsh player'
s.title()
'Vamshi Krishna Adarsh Player'
s="VAMSHI"
s.swapcase()
'vamshi'
s
'VAMSHI'
s='vamshi krishna adarsh player'
s
'vamshi krishna adarsh player'
s.centre(5,'=')
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    s.centre(5,'=')
AttributeError: 'str' object has no attribute 'centre'. Did you mean: 'center'?
s.center(5,'=')
'vamshi krishna adarsh player'
s.center(60,'*')
'****************vamshi krishna adarsh player****************'
"41".zfill(2)
'41'
\
>>> "41".zfill(4)
'0041'
>>> s.ljust(20,'_')
'vamshi krishna adarsh player'
>>> s.ljust(70,'_')
'vamshi krishna adarsh player__________________________________________'
>>> s.rjust(60,'+')
'++++++++++++++++++++++++++++++++vamshi krishna adarsh player'
>>> "41".zfill(10)
'0000000041'
>>> s
'vamshi krishna adarsh player'
>>> s.find("p")
22
>>> s.find('v')
0
>>> s.rfind('v')
0
>>> s.lfind('v')
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    s.lfind('v')
AttributeError: 'str' object has no attribute 'lfind'. Did you mean: 'find'?
>>> s.rfind('a')
24
>>> s.count('a')
5
>>> s.count('v')
1
>>> s.index('m')
2
>>> s.rindex('v')
0
>>> s.rfind('r')
27
>>> s.rindex('r')
27
\
>>> s.find('z')
-1
>>> s.count("z")
0
>>> s
'vamshi krishna adarsh player'
>>> s.split('',2)
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    s.split('',2)
ValueError: empty separator
s.split(' ',2)
['vamshi', 'krishna', 'adarsh player']
s='''multi line comment'''
s.splitlines()
['multi line comment']
s='multi\nline\ncomment'
s.splitlines()
['multi', 'line', 'comment']
s.rsplit('a')
['multi\nline\ncomment']
s='vamshi krishna adarsh player'
s.rsplit('a')
['v', 'mshi krishn', ' ', 'd', 'rsh pl', 'yer']
s.partition('v')
('', 'v', 'amshi krishna adarsh player')
s.rpartition('v')
('', 'v', 'amshi krishna adarsh player')
s.rpartiton('e')
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    s.rpartiton('e')
AttributeError: 'str' object has no attribute 'rpartiton'. Did you mean: 'rpartition'?
s.partition('e')
('vamshi krishna adarsh play', 'e', 'r')
$.join(s)
SyntaxError: invalid syntax
@.join(s)
SyntaxError: invalid syntax
'-'.join(s)
'v-a-m-s-h-i- -k-r-i-s-h-n-a- -a-d-a-r-s-h- -p-l-a-y-e-r'
'$'.join(s)
'v$a$m$s$h$i$ $k$r$i$s$h$n$a$ $a$d$a$r$s$h$ $p$l$a$y$e$r'
s='       vamshi    '
s
'       vamshi    '
s.strip()
'vamshi'
s.lstrip()
'vamshi    '
s.rstrip()
'       vamshi'
s='python full stack'
s
'python full stack'
s.replace('python')
Traceback (most recent call last):
  File "<pyshell#110>", line 1, in <module>
    s.replace('python')
TypeError: replace() takes at least 2 positional arguments (1 given)
s.replace('python','java')
'java full stack'
s.maketrans('aeiou',*****)
SyntaxError: invalid syntax
s.maketrans('aeiou',*****)
SyntaxError: invalid syntax
s.maketrans('aeiou','*****')
{97: 42, 101: 42, 105: 42, 111: 42, 117: 42}
s.translate(s)
'python full stack'
s.translate(s.maketrans('aeiou','*****'))
'pyth*n f*ll st*ck'
s='hii 😀'
s.encode()
b'hii \xf0\x9f\x98\x80'
b'hii \xf0\x9f\x98\x80'.decode()
'hii 😀'
