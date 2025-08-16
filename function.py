# four factor between input-------------------------------no return with argument

# def four_factor(n1,n2):
#     for i in range(n1,n2+1):
#         cnt=0
#         for j in range(1,i+1):
#             if(i%j==0):
#                 cnt+=1
#         if(cnt==4):
#             print(i)

# n1=int(input("enter the number1:"))
# n2=int(input("enter the number1:"))
# four_factor(n1,n2)

# -------------------------------------------------------- return without argument

# def return_without_argument():
#     a=13
#     return a
# x=return_without_argument()
# print(x)
# ----------------------------------
# def return_without_argument():
#     a=13
#     b=20
#     c=45
#     d=23
#     return a,b,c,d
# x=return_without_argument()
# ad=0
# for i in x:
#     ad=ad+i
#     print(i)
# print(ad)


# ----------------------------------------- return with argument

# def return_with_argument(a,b,c,d):
    
#     return a,b,c,d
# x=return_with_argument(12,13,14,15)
# ad=0
# for i in x:
#     ad=ad+i
#     print(i)
# print(ad)



# --------------------------------------- function overloading not supported 
# ---------------------------------------function overriding is supported here example

# def myfunc(a):
#     print("a=",a)
# def myfunc(b):
#     print("b=",b)
# here second function will work and the return value will show result in "b" 
# because of overriding even when the function name is same so overloading is not supported but overriding will work.
# myfunc(12)

# --------------------------------------------------------------------------------------------------------------------------











