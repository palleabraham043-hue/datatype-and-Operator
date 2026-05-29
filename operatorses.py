Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#data types
a=7
b=8
print(a+b)
15
print(a-b)
-1
print(a*b)
56
print(a//b)
0
print(a/b)
0.875
print(a%b)
7
print(a**b)
5764801
#assignment
a=9
b=5
a+=b
a
14
a-=b
a
9
a*=b
a
45
a**=b
a
184528125
a//=b
a
36905625
a%=b
a
0
a/=b
a
0.0
#comparison
a=6
b=4
a==b
False
a!=b
True
a>=b
True
a<=b
False
>>> a<b
False
>>> a>b
True
>>> #logical
>>> a=5
>>> b=3
>>> a<b b<a
SyntaxError: invalid syntax
>>> a<b and b>a
False
>>> a!=b and b==a
False
>>> not False
True
>>> not True
False
>>> #identify
>>> a=1
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> if type(a) is not int:
... 
...     print("true")
... 
...     
>>> 
>>> #membership
...     
>>> a=12345678910
>>> if 10 in a:
... 
... 
...     10
...     print(10)
... 
...     
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    if 10 in a:
TypeError: argument of type 'int' is not a container or iterable
>>> print(20)
20
