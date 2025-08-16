# x=lambda a,b:a if a>b else b
# print(x(20,10))

# wap to find maximum from three input taken from user using lambda function ------------

# a=int(input("enter the 1st number"))
# b=int(input("enter the 2nd number"))
# c=int(input("enter the 3rd number"))

# x=lambda a,b,c:a if a>b and a>c else (b if b>a and b>c else c)
# print(x(a,b,c))

# ---------------------------------------------------------------------------------------

# -------------filter function-----------------------------------------------------------------------

# remove all the empty string from the list using filter function------>

# name=["raj","","ranu","","sanjay","neeraj"]
# def mydata(lst):
#     if lst=="":
#         return False
#     else:
#         return True
# mylist=filter(mydata,name)
# print(list(mylist))

# --------------------same through lambda-------------------------------->
# name=["raj","","ranu","","sanjay","neeraj"]
# x=filter(lambda x:False if x=="" else True, name)
# print(list(x))

# -------------------------------------------------diff example

# name=[10,20,30,10,10,10]
# def mydata(lst):
#     if lst==10:
#         return False
#     else:
#         return True
# mylist=filter(mydata,name)
# print(list(mylist))


# --------------------same through lambda-------------------------------->
# name=[10,20,30,10,10,10]
# x=filter(lambda x:False if x==10 else True, name)
# print(list(x))

# ---------------------------------------------------------------------------------------------------------------#
# -------------------------exception handling------------------------------>
# ------------------------logical errors------------------->
# ----------try and except-------------->
# a=int(input("enter the value of a:"))
# b=int(input("enter the value of b:"))
# try:
#     c=a/b
#     # print(c)
# except:
#     print("not divide by zero")
# else:
#     print(c)
# finally:
#     print("division ho gaya")
# ----------------------------------------------------------------------------------------------------------#











