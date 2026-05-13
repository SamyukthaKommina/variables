Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=10
print(10)
10
c=20
print(c)
20
d=50
print(d)
50
print(D)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    print(D)
NameError: name 'D' is not defined. Did you mean: 'd'?
10a=90
SyntaxError: invalid decimal literal
a5=10
print(a5)
10
a="samyuktha"
b="kommina"
print(a+b)
samyukthakommina
print(a+" "+b)
samyuktha kommina
print(a,b)
samyuktha kommina
#nostart with keyword
while=50
SyntaxError: invalid syntax
if=90
SyntaxError: invalid syntax
a012345678=100
print(a012345678)
100
city="vja"
print(city)
vja
country="INDIA"
print(country)
INDIA
samyuktha kommina
SyntaxError: invalid syntax
SyntaxError: invalid syntax
SyntaxError: invalid syntax
a=10,b=20
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=10;b=20
print(a+b)
30
a=10
b=20
print(a,b)
10 20
a,b=2,3
print(a,b)
2 3
a=b=c=20
print(a,b,c)
20 20 20
a=2,3,4,5
print(a)
(2, 3, 4, 5)
a,b,c=(1,2,3)
print(a,b,c)
1 2 3
a=20
del(a)
print(a)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a5'?

#special characters
>>> @=10
SyntaxError: invalid syntax
>>> #=20
>>> $=2
SyntaxError: invalid syntax
>>> _=30
>>> print(_)
30
>>> 
>>> #nospace
>>> name user="sam'
SyntaxError: unterminated string literal (detected at line 1)
>>> name user="sam"
SyntaxError: invalid syntax
>>> name_user="sam"
>>> print(name_user)
sam
>>> 
>>> #case sensitive
>>> age=10
>>> print(age)
10
>>> aGe=10
>>> print(age)
10
>>> AGE=20
>>> print(Age)
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    print(Age)
NameError: name 'Age' is not defined. Did you mean: 'age'?
>>> aGe=80
>>> print(agE)
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    print(agE)
NameError: name 'agE' is not defined. Did you mean: 'age'?
