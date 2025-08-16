#  no return no argument---------------------------------->

# def addition():
#     a=int(input("enter 1st number"))
#     b=int(input("enter 2nd number"))
#     c=a+b
#     print(c)
# addition()


# return with argument----------------------------------->

# def addition(a,b):
#     c=a+b
#     return c
# d = addition(10,20) # code strat from here it checks the name of function that is addition 
#                                 and it will check if the addition function is there or not

# print(d)

# argument with no return--------------------------------------------------------------------------||

# def addition(a,b):
#     e=a+b
#     print(e)
# addition(10,20)


# -------------------> or also this way------>

# def addition(a,b):
#     c=a+b
#     print(c)
# c=int(input("enter 1st number:"))
# d=int(input("enter 2nd number:"))
# addition(c,d)
# ------------------------------------------------------------------------------------------------||

# no argument with return------------------------------------------->

# def addition():
#     a=int(input("enter value of a:"))
#     b=int(input("enter value of b:"))
#     c=a+b
#     return c
# d=addition()
# print(d)

# ----------------------------------------------------------------->


# simple interest function(p*r*t/100)---------------------------------------------------------------------||

# def interest():
#     p=int(input("enter the principal"))
#     r=int(input("enter the rate"))
#     t=int(input("enter the time"))
#     s=(p*r*t)/100                    # use () in case of * or / since system may do division of "t" first cause of BODMAS concept
#                                                     so using () means first do multiplication then do division
#     print(s)
# interest()

# --------------------------------------------------------------------------------------------------------||


# wap to check the given number 3 digit number is armstrong or not--------------->

# n=int(input("enter the number:"))
# r=n # to save the number to later compare with result
# a=n%10 # gives 1st number to use power3 condition
# n=n//10 # gives remaining two numbers to again use modulus
# b=n%10 # gives 2nd number
# n=n//10 # gives last number since we take only 3 digit number

# s=(n**3)+(b**3)+(a**3)
# if(r==s):
#     print("armstrong",s)
# else:
#     print("not armstrong",s)


# wap to check the given character is consonent or not----------------------------->

# s=input("enter the Character:=")
# for i in s:
#     if(i=="a" or i=="e" or i=="i" or i=="o" or i=="u"):
#         print("vowels=",i)
#     else:
#         print("consonent=",i)
        

# wap to find fibbonacci series------------------------------->

# n=int(input("enter the number:"))
# x=0
# y=1
# i=0
# z=0
# while(i<=n):
#     print(z)    
#     x=y
#     y=z
#     z=x+y
#     i=i+1


# wap to sum of the natural digit 1+2+3+4-----n

# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
#     print(sum) # shoes inner loop answers
# print("sum:",sum) # shows main answer



# wap to find 1^2-2^2+3^2-4^2+5^2------n^2

# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     if(i%2==0):
#         sum=sum-(i**2)
#         print(sum)
#     else:
#         sum=sum+(i**2)
#         print(sum)
# print(sum)

# wap to find 1^2 + 2^3 + 3^2 + 4^3 + 5^2 + 6^3-------

# n=int(input("enter the number:"))
# sum=0
# for i in range(1,n+1):
#     if(i%2==0):
#         sum=sum+(i**3)
#         print(sum)
#     else:
#         sum=sum+(i**2)
#         print(sum)
# print(sum)

# ------------------------------------------------------------------------||
# list value extraction example----------------------->
# a=[1,2,3.0]
# print(a[1])
# print(a[-1])
# print(a[:2])
# print(a[::2])
# print(a[::-1])
# -----------------------------------------------------------------------

# -------------------STRING-----------------------------------------------------------------------------||

# x="amit kumar"
# print(x)
# print(x[2]) # print 2nd index
# print(x[:3]) # start from 0 index till 2nd since in python program run 1 less.
# print(x[3:]) # start from 3rd index to the last.
# print(x[1::2]) # start from index 1 and then jump 1 charcter to next since in python program run 1 less than given(here given was 2).
# print(x[::-2]) # start from index -1 and then jump 1 charcter to next since in python program run 1 less than given(here given was -2).
# print(x[-1::]) # only give last element since we have not given nothing after ::
# print(x[-1::-1]) # reverse the whole name 
# print(x[::-1]) # also reverse the whole name

# --------------------------IDENTITY OPERATOR---------------------------------------------------------------||

# x=2
# y=4
# print(x is y) # this is false since x and y is diff.

# a=['amit','pooja']
# b=['amit','pooja']
# c=a
# print(a is c) # this is true cause we assign a's address to c'address so it will give true.
# print(a is b) # this is false even if value are same cause of diff. address this give false.


















