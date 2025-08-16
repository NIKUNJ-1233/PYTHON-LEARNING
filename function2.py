# ----------------------------- Positional argumnet
# def myfunc(x,y):
#     print(f"x={x} and y={y}")
# myfunc(12,13)

# --------------------------------keyword argumnet

# def myfunc(x,y):
#     print(f"x={x} and y={y}")
# myfunc(y=12,x=13)

# -----------------------------------variable length argument

# def myfunc(*n):
#     ad=0
#     for i in n:
#         ad=ad+i
#     print("sum=",ad)

# myfunc(10)
# myfunc(10,20,30)

# -------------------------------------------LAMBDA function

# s=lambda x:x*x
# print(s(10))

# a1=lambda a=45,b=46:a if a>b else b
# print(a1())

# ------------------------------------------------Sequence(List)

# wap to sort the given list in ascending and descending order(bubble sort)--------
# l=[12,67,45,32,43,32,43,32]
# x=len(l)
# # print(x)
# for i in range(x):
#     # print(l[i])
#     for j in range(i+1,x):
#         if(l[i]<l[j]):   #dscending < , Ascending >
#             # l[i],l[j]=l[j],l[i]
#             temp=l[i]
#             l[i]=l[j]
#             l[j]=temp
# print(l)
# -----------------------------------------------------------------------------------
# l=[12,67,45,32,43,32,43,32]
# # print(type(l))
# for i in l:
#     print(i)
# print(l[0])
# print(l[0:5:2])
# ---------------------------------------------------------















