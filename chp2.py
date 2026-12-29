# \n means next line(it breaks the line)
str1="my name is samyami.\nMy sister name is sampada"
print(str1)
# for tab space we use \t
str2="my name is samyami.\tMy sister name is sampada"
print(str2)

# concatenation= adding two  strings together
a= "sam"
b= "sangroula"
print(a+b)

#len of str( it calculate space and special char too)
print(len("sampada"))

# we can add " " empty string too
a= "sam"
b= " "
c= "sang"
print(a+b+c)

# indexing (position or numbering and it starts with zero and space, specail char also do indexing )
str = "samyami sangroula"
print(str[0]) #we cant modify in indexing with new number

# slicing (accessing parts of a  string)
# str[starting index:ending index] ending index is not included
str="sampada ssangroula"
print(str[2:5])

