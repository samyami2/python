print("hello world")
print("my name is samyami sangroula")
print("my age is 21")
print("mya name is samyami","my age is 21")
print(20)
print(40+30)

name= "samyami" #string
age = 23
price = 25.99
print(name,age,price)

print("my name is: ", name)
print("my age is: ", age)
print("Price of goods is: ",price)

age2 = age 
print (age2)

print(type(name))
print(type(age))
print(type(price))

#int can be - + 0
#data type (int,str,float,boolean,none)

a = True
print(type(a))

a=3
b=5
sum = a+b
print(sum)

"""
multiline
comment
"""
print(a%b)#remainder(modulo)
print(a**b)# it means calculating a power b
#if we want to check equality we do double == and ! this means not
a=50
b=60
print(a==b)
print(a%b)

#assignment operator
num=10
print("num : ", num)

#if we want to add the number in upper number we can use
num += 10
print(num)
num -=10
print(num)
num*=5
print(num)
num /= 5
print(num)
num %= 5
print(num)
num **= 5
print(num)

# logical operators
#  not = gives us oppeosite 
a=5
b=4
print(not False)
print(not(a>b))

# and operator works when both the value are true and if one value is false it return false
val1=True
val2=False
print("and operator: ", val1 and val2)

# or operator use tell us if any value is tru i will tell its true
print("OR operator: ", val1 or val2)

# Type cast
a= int("2")
b =5
print(type(a))
sum = a+b
print(sum)

# input in python(can write name in terminal)
name=input("enter your name: ")
print("Welcome", name)

val= int(input ("enter some value:"))
print(type(val), val)#it convert everything into string

