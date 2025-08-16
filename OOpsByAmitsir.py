# creating class----------------------->

# class number: # class name is number and class is reserved keyword
#     n=10 # variable of class
#     m=20 # 2nd variable of class 
# n1=number() # n1 object of class number
# n2=number() # n2 object of class number
# print(n1.n)
# print(n2.m)

# class student:
#     name='amit' # variable of class
#     def a(self): # in a class we need to pass argumnet if not passed then it will not work
#         print("my name is amit")
# s=student() # object of class student

# s.a() # calling of function 'a' and it will show what is inside function 'a'

# print(s.name) # to print a variable of class student that is 'name'- amit
    
# ------------------------------------||--------------------------------------||----------------------------------------->

# class emp:
#     def getdata(self):
#         self.a=int(input("enter the number:"))
#     def showdata(self):
#         print("the value of a",self.a)
# e=emp()
# e.getdata()
# e.showdata()
# ------------------------------------------------>
#  addition of two numbers with class without constructor:

# class emp:
#     def getdata(self):
#         self.a=int(input("enter the 1st number:"))
#         self.b=int(input("enter the 2nd number:"))
#     def addition(self):
#         self.c=self.a+self.b
#     def showdata(self):
#         print("the value of a",self.c)
# e=emp()
# e.getdata()
# e.addition()
# e.showdata()

# --------------------------------------------------------------->
# addition of two complex numbers

# class complex1:
#     def getdata(self):
#         self.a=int(input("enter the 1st real number:"))
#         self.b=int(input("enter the 1st imaginory number:")) 
#         self.c=int(input("enter the 2nd real number:"))
#         self.d=int(input("enter the 2nd imaginory number:"))
#     def addition(self):
#         self.e=self.a+self.c
#         self.f=self.b+self.d
#     def showdata(self):
#         print("the value of input:",self.e,self.f, "i")
# g=complex1()
# g.getdata()
# g.addition()
# g.showdata()
# ------------------------------------------------------------------------->

# addition of distance

# class distance:
#     def getdata(self):
#         self.a=int(input("enter the 1st km:"))
#         self.b=int(input("enter the 1st meter:")) 
#         self.c=int(input("enter the 1st centimeter:"))
#         self.d=int(input("enter the 2nd km:"))
#         self.e=int(input("enter the 2nd meter:")) 
#         self.f=int(input("enter the 2nd centimeter:"))
#     def addition(self):
#         self.g=self.a+self.d
#         self.h=self.b+self.e
#         self.i=self.c+self.f
#         if self.i>100:
#             self.h=self.h+1
#             self.i=self.i-100
#         if self.h>1000:
#             self.g=self.g+1
#             self.h=self.h-1000
#     def showdata(self):
#         print("the value of distance total:",self.g,"km",self.h,"meter",self.i,"centimeter")
# j=distance()
# j.getdata()
# j.addition()
# j.showdata()

# ------------------------------------------------------------------------->
# addition of time

# class time:
#     def getdata(self):
#         self.a=int(input("enter the 1st hour:"))
#         self.b=int(input("enter the 1st minute:")) 
#         self.c=int(input("enter the 1st second:"))
#         self.d=int(input("enter the 2nd hour:"))
#         self.e=int(input("enter the 2nd minute:")) 
#         self.f=int(input("enter the 2nd second:"))
#     def addition(self):
#         self.g=self.a+self.d
#         self.h=self.b+self.e
#         self.i=self.c+self.f
#         if self.i>60:
#             self.h=self.h+1
#             self.i=self.i-60
#         if self.h>60:
#             self.g=self.g+1
#             self.h=self.h-60
#     def showdata(self):
#         print("the value of distance total:",self.g,"hour",self.h,"minute",self.i,"second")
# j=time()
# j.getdata()
# j.addition()
# j.showdata()

# ---------------------||--------------------------||-------------------------------||-------------------------------------------||
# ------------------------------>
# example without taking input from user pass values in getdata to show values of a,b,c

# class emp:
#     def getdata(self,a,b,c):
#         self.t=a
#         self.r=b
#         self.y=c
#     def showdata(self):
#         print("the values are:",self.t,self.r,self.y)
# e=emp()
# e.getdata(11,12,13)
# e.showdata()

# constructor example-------------------------------------------------------------->

# class emp:
#     def __init__(self,a,b,c): # argument or parameterise constructor 
#         self.t=a
#         self.r=b
#         self.y=c
#     def showdata(self):
#         print("the values are:",self.t,self.r,self.y)
# e=emp(11,12,13)
# e.showdata()

# ------------------------||-------------------------||----------------------------||------------------------------------>
# constructor another example------------------------------>

# class car:
#     def __init__(self,modelname,year):
#         self.modelname = modelname
#         self.year = year
#     def display(self):
#         print(self.modelname,self.year)
# c1=car("toyota",2025)
# c1.display()

#  addition of complex number through constructor--------------------------------------------------->

# when input given by user--------->

# class complex1:
#     def __init__(self):
#         self.a=int(input("enter the 1st real number:"))
#         self.b=int(input("enter the 1st imaginory number:")) 
#         self.c=int(input("enter the 2nd real number:"))
#         self.d=int(input("enter the 2nd imaginory number:"))
#     def addition(self):
#         self.e=self.a+self.c
#         self.f=self.b+self.d
#     def showdata(self):
#         print("the value of input:",self.e,self.f, "i")
# g=complex1()
# g.addition()
# g.showdata()

# user input another method------------------->

# class complex1:
#     def __init__(self,a,b,c,d):
#         self.a=a
#         self.b=b
#         self.c=c
#         self.d=d
#     def addition(self):
#         self.e=self.a+self.c
#         self.f=self.b+self.d
#     def showdata(self):
#         print("the value of input:",self.e,self.f, "i")    

# a=int(input("enter the 1st real number:"))
# b=int(input("enter the 1st imaginory number:")) 
# c=int(input("enter the 2nd real number:"))
# d=int(input("enter the 2nd imaginory number:"))            
# g=complex1(a,b,c,d)
# g.addition()
# g.showdata()

# when we pass values----------------------->
# class complex1:
#     def __init__(self,a,b,c,d):
#         self.a=a
#         self.b=b
#         self.c=c
#         self.d=d
#     def addition(self):
#         self.e=self.a+self.c
#         self.f=self.b+self.d
#     def showdata(self):
#         print("the value of input:",self.e,self.f, "i") 

# g=complex1(5,6,7,8)
# g.addition()
# g.showdata()

# ------------------------||----------------------------||---------------------------------||---------------------------------->

# Data abstraction or Data hiding------------------>

# class bike:
#     def __init__(self,model,price):
#         self.model=model
#         self.__price=price # now price is private data due to "__" so it cannot be accesed outside class through an object
#                            # but it will work inside function.
#     def show(self):
#         print(self.model,self.__price)
# b=bike('jawa',200000)
# b.show()
# print(b.model)
# print(b.__price)  # this will give error since it is a private data and it cannot be used outside class and its functions
                    #  it will only work inside class and its functions because it is now private duje to "__".  
# ----------------------------------------------------------------------------------------------------------------------------||

# Destructor example-------------------------------------------------------------------->

# class point:
#     def __init__(self,x=0,y=0):
#         self.x=x
#         self.y=y
#     def __del__(self): # this is destructor "__del__".

#         class_name = self.__class__.__name__ # class_name is just a variable and we can name it anything but inside it
#                                              # ("self.__class__.__name__") is a defined attributes. this callback the class ("point").
#                                              # that will always be same and needs to be passed.

#         print(class_name,"destroyed") # this will show ("point destroyed") cause we saved "point class" inside the "class_name" variable.
# pt1=point()
# pt2=pt1 # saves the value of pt1 in pt2 in the same address
# pt3=pt1 # saves the value of pt1 in pt2 in the same address
# print(id(pt1), id(pt2), id(pt3)) # prints the address of the ids of the objects





# --------------------------------------in vscode we not need "del pt1,pt2,pt3" since it automatic delete the class.
# del pt1 # deletes the address of pt1
# del pt2 # deletes the address of pt2
# del pt3 # deletes the address of pt3
# -------------------------------------in vscode we not need "del pt1,pt2,pt3" since it automatic delete the class.


# -----------------Destructor for only one object------------------------------------------------------------------------>

# class point:
#     def __init__(self,x=0,y=0):
#         self.x=x
#         self.y=y
#     def __del__(self): # this is destructor "__del__".

#         class_name = self.__class__.__name__ # class_name is just a variable and we can name it anything but inside it
#                                              # ("self.__class__.__name__") is a defined attributes. this callback the class ("point").
#                                              # that will always be same and needs to be passed.

#         print(class_name,"destroyed") # this will show ("point destroyed") cause we saved "point class" inside the "class_name" variable.
# pt1=point()
# print(id(pt1)) # prints the address of the id of the objects.






# -------------------------------------in vscode we not need "del pt1" since it automatic delete the class.
# del pt1 
# -------------------------------------in vscode we not need "del pt1" since it automatic delete the class.

# ----------------||-----------------------------||---------------------------||------------------------||-----------------||----->

# inheritance -------------------------------------------------------------------------->

# 1.single inheritance ------> Class a(parent)
#                                 |
#                              class b(child)

# 2. multiple---------------> class a       class b (parents class)
#                                |             |
#                                    class c (child class)

# 3. multilevel----------------> class a(parent)
#                                 |
#                               class b(child)
#                                 |
#                               class c(child of b)

# 4. hirarchical---------------------> class a(parent)
#                                      |
#                            class b   class c     class d (childs classes)
# 
# 

# 5.hybrid (diamond problem)------------>class a(parent)
#                                    |            |
#                                class b        class c (childs of a)
#                                     |           |     
#                                        class d (child of b,c)
# 


# single level Example---------------------------------------------------------------------------------------------------------->

# class car:
#     def show(self):
#         print("base")
# class nano(car):
#     def display(self):
#         print("nano")
# c=car()
# n=nano()

# c.show()
# # c.display() # this will give error since parent class cannot use child class attribute.
# n.display()
# n.show() # this will not give any error since child class inherits the attributes of parent class in this case "car" class.
 

# multilevel example------------------------------------------------------------------------------------------------------------>

# class car:
#     def show(self):
#         print("parent class")
# class tata(car):
#     def display(self):
#         print("child of car class")
# class engine(tata):
#     def show1(self):
#         print("child of class tata")
# c=car()
# t=tata()
# e=engine()

# c.show() # show "parent class".
# t.show() # show "parent class" since it is child of "car class".
# t.display() # show "child of car class" since diplay is function of "tata" that is child of "car parent class".
# e.show() # show "parent class" since it get the inheritance from "tata" and tata inherit from "car".
# e.display() # show "child of car" since "engine"  is child of   "tata parent for engine class" .
# e.show1() # show "child of class tata" .


# multiple example----------------------------------------------------------------------------------------------------------->

# class car:
#     def show(self):
#         print("parent class 1")
# class tata():
#     def display(self):
#         print("parent class 2")
# class engine(tata,car):
#     def show1(self):
#         print("child of class car and tata")
# c=car()
# t=tata()
# e=engine()

# c.show() # show "parent class 1"
# t.display() # show "parent class 2"
# e.show() # show "parent class 1" since it is child of "car" class.
# e.display() # show "parent class 2" since it is also child of "tata" class.
# e.show1() # show "child of car and tata" since it is child of "car" nad "tata" classes.

# hirarchical example---------------------------------------------------------------------------------------------------------->

# class car:
#     def show(self):
#         print("parent class")
# class honda(car):
#     def display(self):
#         print("child 1 of 'car' class")
# class tata(car):
#     def display1(self):
#         print("child 2 of 'car' class")
# class nano(car):
#     def display2(self):
#         print("child 3 of 'car' class")
# c=car()
# h=honda()
# t=tata()
# n=nano()

# c.show() # show "parent class"
# h.show() # show "parent class" since 'honda' is child class of 'car' class
# h.display() # show "child 1 of car class"
# t.show() # show "parent class" since 'tata' is child class of 'car' class
# t.display1()# show "child 2 of car class"
# n.show()# show "parent class" since 'nano' is child class of 'car' class
# n.display2()# show "child 3 of car class"

# hybrid example (diamond problem)--------------------------------------------------------------------------------------------------->

# class car:
#     def show(self):
#         print("parent class")
# class nano(car):
#     def show1(self):
#         print("child 1 of 'car' class")
# class tata(car):
#     def show2(self):
#         print("child 2 of 'car' class")
# class engine(nano,tata):
#     def show3(self):
#         print("child of class 'nano'  and 'tata' ")
# c=car()
# n=nano()
# t=tata()
# e=engine()

# c.show()# show "parent class"

# n.show()# show "parent class" since 'nano' class is child of 'car' class so it will inherit its properties.
# n.show1()# show "child 1 of 'car' class"

# t.show() # show "parent class" since 'tata' class is child of 'car' class so it will inherit its properties.
# t.show2() # show "child 2 of 'car' class".

# e.show() # show "parent class" since it is child of 'nano' and 'tata' class 
#          # so it can also take properties from parent of 'tata' and 'nano' class that is 'car'.

# e.show1() # show "child 1 of 'car' class" since it is child of 'nano' class.
# e.show2() # show "child 2 of 'car' class" since it is child of 'tata' class.
# e.show3() # show "child of class 'nano' and 'tata' ".

# --------------------||---------------------------||-----------------------------||--------------------------||----------------->

# constructor in inheritance--------------------------------->














# polymorphism method overriding / function overriding in inheritance class-------------------------------->

# class plane:
#     def show(self): # same name function
#         print("plane")
# class heli(plane):
#     def show(self): # same name function
#         # super().show() # to resolve ambiougity in inheritance class to access the method of parent class.in case of method overriding 
#         print("heli")
# # p=plane() 
# # p.show()# to show the "plane"
# h=heli()
# h.show()

# function or method overriding in normal class---------->
# class car:
#     def show(self): # same name function
#         print("car")
#     def show(self): # same name function
#         print("bike")
# c=car()
# c.show() # show "bike " cause of method overriding

# ----------||----------------------||--------------------||

#  function or method overriding in normal class and constructor---------->
# class car:
#     def __init__(self): # call itself since it is constructor 
#         print("car")
#     def __init__(self): # call itself since it is constructor
#         print("motor")
#     def move(): # other function that need to be called
#         print("bike")
        
# c=car() # show "motor" since constructor calls itself and always last one will be called due to method overriding
# c.move() # show "bike"

# ------------||--------------------||----------------------||

# FUNCTION OVERLOADING DOES NOT WORK IN PYTHON BUT IF YOU WANT TO USE IT THEN WE NEED DISPATCH LIABRARY

# ----------||-----------------------||-----------------------||

# -----------||--------------------------||------------------------------||--------------------------||------------------------>

# issubClass() and   isInstance()  (isInastance checks object of that class) -------------------------------------->

# class c1:
#     def summation(self,a,b):
#         return a+b
# class c2:
#     def multiplication(self,a,b):
#         return a*b
# class d1(c1,c2):
#     def divide(self,a,b):
#         return a/b
# d=d1()
# print(issubclass(d1,c2)) # return true since d1 is subclass of c2.
# print(issubclass(d1,c1)) # return true since d1 is subclass of c1.
# print(issubclass(c1,c2)) # return false since c1 is not subclass of c2.
# print(issubclass(c1,d1)) # return false since c1 is not subclass of d1.


# print(isinstance(d,c1)) # d is object of d1 but c1 is parent of d1 so d also will be object of c2.
# print(isinstance(d,c2)) # d is object of d1 but c2 is parent of d1 so d also will be object of c2.
# print(isinstance(d,d1)) # d is object of d1.

# all will return true in this case.

# ----------||------------------||---------------------||----------------------||---------------||--------------------||

# three types of memory static , stack and heap memory.

# TRY AND EXCEPT (ERROR HANDLING):----------------------------------->

# a=['amit','ankit','anas']
# try: # we put code that may give an error.
#     for i in range(5):
#         print(i)
#         print(a[i])
# except: # if error occur then do not stop program insted show this message.
#     print("out of range")

# -------------------------------------->

# def reciprocal(num1):
#     try:
#         reci = 1/num1
#     except:
#         print("we cannot divide by zero")
#     else:
#         print(reci)
# # calling function and passing values
# reciprocal(4) # this one will not show any error .
# reciprocal(0) # this will give error so the message inside the except block will run insted of program intruption.

# ------------------------------------------->

# try:
#     n=int(input("enter the number:"))
#     if(n<0):
#         raise ValueError # we define error handling since it is not predefined.
#     elif(n>18):
#         print("valid for voting")
#     else:
#         print("not valid")
# except ValueError: # in except we call the ValueError that we raised for the defined error.
#     print("value error")

# ------------------------------------------->

# class newword(Exception): # here newword is a subclass of built-in class that is Exception class.so newword will take all properties of
#                                                   #  Exception class  and newwrod will work even if it os not defined as an error
#     pass

# try:
#     input_num=int(input("enter the number:"))
#     if (input_num <18):
#         raise newword
#     else:
#         print("eligible to vote")
# except newword:
#     print("Exception occured: invalid age")

# -------------||-------------------||-----------------------||-----------------------||-----------------------||--------------------||

# FILE HANDLING---------------------------------------------------------->

# f=open("test.txt")
# print(f.read()) # show whatever is written in that file from start if it is empty it will show nothing.

# # --------------------------------------------------------------------------->

# f=open("test.txt","w") # (write mode) to write we need to add "w" and then  we can write inside file . 
#                                    # it will remove old data and add whatever we write
# f.write("hello") # this will be added to file if file is empty but if any old data will was there that old data will be removed.

# f=open("test.txt") # to see what is written now after writing we need to open file again without "w".

# print(f.read()) # now it will show whatever we have written inside it.

# # --------------------------------------------------------------------------->

# f=open("test.txt","a") # (append mode)

# f.write("bhopal") # this will be added at last of old data. so this will show "hello bhopal".

# f=open("test.txt") # to see what was appended we need to open file again.

# print(f.read()) # this will show "hello bhopal".

# ----------------||--------------------------||----------------------------||-------------------------||-----------------------||

# INPUT / OUTPUT----------------------------------->

# print("hello") # show hello.

# print("hello\nbhopal") # show hello in one line and bhopal in another.

# print("hello\tbhopal") # show hello space bhopal.

# print("hello\\nbhopal") #  double \\n remove property of \n and it will show hello\nbhopal.

# print("hello\\tbhopal") # double \\t remove property of \t and it will show hello\tbhopal.

# print(3*"hello") # show hello 3 times.

# print("hello" + "bhopal") # show hellobhopal since in pyhton string can be added.

# print("hello" "," "bhopal") # it will show hello,bhopal since we  added "," inside "hello  "," bhopal".

# SEPRATOR------------------------------>
# a=1
# b=2
# c=3

# print(a,b,c, sep=",") # show 1,2,3 comma seprator.

# print(a,b,c, sep=".....") # show 1.....2.....3 since we have given "....." as seprator.

# ----------||-------------------||--------------------||----------------------------------||

# a=10
# b=20
# print(a,end="") # show 1020 in a single line cause we used end="".
# print(b)

# -------------------------------------------------------------------->

# k=2
# j=4
# print("k=%i,j=%f" %(k,j)) # %i shows first argument value in integer and %f shows 2nd argument value in float type value.


# name='bhopal'
# print('hello %s' %name) # show hello bhopal cause we printed bhopal by using %s(string).

# name='bhopal'
# print('hello (%20s)' %name) # show 'hello and then 20 spaces then print bhopal.
# print('hello (%-20s)' %name) # show 'hello bhopal and the give 20 spaces.

# a,b,c=1,2,3

# print('the value of a={0}'.format(a)) # a={0} show index value of "0" in a,b,c.

# print('the value of a={0},the value of b={1}'.format(a,b)) # a={0} show index value of "0" in a,b,c.
#                                                                #  and b={1} show index value of "1" in a,b,c.

# print('the value of a={1},the value of b={0}'.format(a,b)) # a={1} show index value of "1" in a,b,c. 
#                                                                # and b={0} show index value of "0" in a,b,c.

# print('the value of a={one},the value of b={two}'.format(one=a,two=b)) # a={0ne} show index value of "a" in a,b,c. 
#                                                                # and b={two} show index value of "b" in a,b,c.                                                               

# ------------------------------------------------------------------------------------------------------------------------------>



































