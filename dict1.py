# d={100:"ram",200:"shyam",300:"radheshyam",400:"ghanshyam",100:"sitaram"}
# print(type(d))
# print(d[100]) # at first there was "ram" but it was overwritten by "sitaram" sice key was same
# print(d)
# for i in d.values():
#     print(i)
# for j in d.keys():
#     print(j)

# wap to take empty dict and add data from user

# d={}
# n=int(input("enter the no of data:"))
# for i in range(n):
#     print(f"enter the {i+1} data")
#     k=input("enter the keys:")
#     v=input("enter the values:")
#     d[k]=v
# print(d)

# d1={100:"a",200:"b"}
# d2={100:"hello",200:"bhopal",300:"scds"}
# d1.update(d2) # overwrite d1 
# print(d1)
# d1.pop(100)
# print(d1)
# d1.popitem() # remove a data randomly
# print(d1)
# ----------------------------------------------

# d={'100':'value1',"200":"value2"}
# print(d.get('100')) # returns the value coresponding to key
# print(d.items()) # returns list of tuples and in them key and value both are inside
# for i,j in d.items():
#     print(i,"----",j)
# d1=d.copy()
# print(d1)
# d.clear()
# print(d)

# -------------------------------------wap to crud on dictionary
# d={} # to create a empty dictionary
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
#         print("add data to the dictionary:")
#         n=int(input("enter the no of data:"))
#         for i in range(n):
#            print(f"enter the {i+1} data")
#            k=input("enter the keys:")
#            v=input("enter the values:")
#            d[k]=v
#     elif(ch==2):
#         print("read")
#         print(d)

# # or this method
#         # for i,v in d.items():
#         #     print(i,"---------------------",v)

#     elif(ch==3):
#         print("udate data to the dictionary:")
#         n=int(input("enter the no of data:"))
#         for i in range(n):
#            print(f"enter the {i+1} data")
#            k=input("enter the keys:")
#            v=input("enter the values:")
#            for j in d.keys():
#                if(j==k):
#                    d[k]=v
           
#     elif(ch==4):
#         print("delete data from the dictionary:")
#         n=int(input("enter the no of data to delete:"))
#         for i in range(n):
#            print(f"enter the {i+1} data")
#            k=input("enter the key:")
#            d.pop(k)
#         #    for j in d.keys():
#         #        if(j==k):                            currently not working sir will tell later
#         #            d.pop(k)
           
#     elif(ch==5):
#         print("program closed")
#         break
#     else:
#         print("wrong choice")
#         continue









