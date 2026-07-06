Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
s='python programming'
s.startswith('py')
True
s.startswith("java")
False
s.endswith("programming")
True
s.endswith("python")
False
s.isalpha()
False
s="vamshi"
s.isalpha()
True
s.isalnum()
True
s="vamshi_nani")
SyntaxError: unmatched ')'
s="vamshi_nani"
s.isalnum()
False
s.isupper()
False
s.islower()
True
"vamshi nani"
'vamshi nani'
s="vamshi nani"
s.isspace()
False
" "=s
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
s=" "
s.isspace()
True
s="Vamshinani adarsh"
s.istitle()
False
s="Vamshi Adarsh"
s.istitle()
True
s="my_var"
>>> s.isidentifier()
True
>>> s="8vamshi"
>>> s.identifier()
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    s.identifier()
AttributeError: 'str' object has no attribute 'identifier'. Did you mean: 'isidentifier'?
>>> s.isidentifier()
False
>>> s=74.57
>>> s.isdecimal()
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    s.isdecimal()
AttributeError: 'float' object has no attribute 'isdecimal'
>>> 45.23.isdecimal()
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    45.23.isdecimal()
AttributeError: 'float' object has no attribute 'isdecimal'
>>> '23.3'.isdecimal()
False
>>> '123'.isdecimal
<built-in method isdecimal of str object at 0x00000232EC0BA7C0>
>>> '123'.isdecimal()
True
>>> 'abc'.isdecimal()
False
>>> "abc123".isdigit()
False
>>> "abc".isdigit()
False
>>> '1234'isdigit()
SyntaxError: invalid syntax
>>> '1234'.isdigit()
True
>>> " 1 2".isdigit()
False
>>> '12345466788'.isdigit()
True
>>> l=[]
>>> l=list[]
SyntaxError: invalid syntax
>>> l=list()
