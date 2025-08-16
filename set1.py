# s={1,2,3,4,5,6,6,6,6,6,6,6,6,6,6}
# print(type(s))
# print(s)
# x=s.pop()
# # print(x)
# s.add(23)
# print(s)
# s.add("HELLO")
# print(s)
# s.remove(3)
# print(s)
# s2=s.copy()
# s.clear()
# print(s)
# print(s2)
# s2.update([5,8,33,22,7,666])
# print(s2)


# bjp={1,2,3,4}
# cong={3,4,6,5}
# print(bjp.intersection(cong)) # repeatable values will show
# print(bjp.union(cong)) # merge same values and count them as one

# s={i for i in range(10)} # set comprehension
# print(s)

# s2={3,5,6,8,9}
# s3={3,5,6,8}
# print(s2.difference(s3))  # diffrent value of s2 that is "7" will show in camparision of s3
# # s2=frozenset(s2) # convert set mutable behaviour values to immuatable and the we can not change set in any form.
# s2.remove(9)
# print(s2)
# # x=s2.remove(9) show key error since 9 was removed
# # x=s2.discard(9) not show error show none
# x=s2.discard(3)
# print(x)
# print(s2)




# wap to make a crud operation on a set

# s=set() # to create a empty set
# while(True):
#     print('''  
#     press 1 for create:
#     press 2 for read:
#     press 3 for update:
#     press 4 for delete:
#     press 5 for exit:
    
# ''')
#     ch=int(input("enter your choice:"))
#     if(ch==1):
#         n=int(input("enter the number of data"))
#         for i in range(n):
#             print(f"enter the {i+1}data:")
#             data=input("enter the data:")
#             s.add(data)
#         print("add data")
#     elif(ch==2):
#         print("read")
#         print(s)
#     elif(ch==3):
#         print("update")
#         n=int(input("enter the number of data"))
#         for i in range(n):
#             print(f"enter the {i+1}data:")
#             data=input("enter the data to update:")
#             s.update([data])
#     elif(ch==4):
#         print("delete")
#         n=int(input("enter the number of data to delete"))
#         for i in range(n):
#             print(f"enter the {i+1}data:")
#             data=input("enter the data:")
#             s.discard(data)
#     elif(ch==5):
#         print("program closed")
#         break
#     else:
#         print("wrong choice")
#         continue
# ----------------------------------------------------------------------




 
       












