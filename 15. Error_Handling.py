# i=0
# while i<=5:
#     print("srujan")
#Types of exceptions:
# 1. Zero Division Error
# 2. Value Error
# 3 .type error
# 4. name error
# 5. index error
# 6. key error
# 7. file not found error

# To handle an error we use try, except.

# 1. Zero Division Error :
# try:
#     num = int (input ("enter the numerator "))
#     dem =  int (input ("enter the denominator "))
#     divi = num/dem
#     print(divi)
# except ZeroDivisionError:
#     print("error")
#     print("invalid")
# value error
# try:
#     a = int(input("enter yu: "))
#     print(a)
# except ValueError :
#      print("error")
#      print("invalid")
# type error
# try :
#      a = 10
#      b="5"
#      print(a+b)
# except TypeError:
#      print("error")
#      print("invalid")
# name error
# try :
#      a = 10
#      b=5
#      print(c)
# except NameError:
#      print("error")
#      print("invalid")  

 # index error
try :
    s= "error"
    print(s[10])
except IndexError:
     print("error")
     print("invalid")
