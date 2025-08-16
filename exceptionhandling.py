# try:
#     age=int(input("enter your age"))
#     if(age<=0):
#         raise ValueError
#     elif(age<18):
#         print("not valid for vote")
#     else:
#         print("valid age")
# except ValueError:
#     print("value not valid",ValueError)

# ------------------------------------------------------------------------------#

# file handling methods----------------------------->

# f=open("text1.txt")
# print(f.read()) # reads whole file
# print(f.readline())  # read 1st line and use many .readline() to see next line by line data
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.read(10)) # read first 10 characters start from line 1st.

# ------------------------------------make a file management system using file handling ----------------------------------------->

# f=open("test.txt","w")
# f.write("hello bhopal") # do not add it overwrites the data also if file not exist it will create a new one and then add data


# --------------amit sir pattern programming class-------------------------------------------#


# for i in range(3):
#     print(i)

# for i in range(1,4): #output will come vertically
#     print(i)

# for i in range(1,4): #output come in horizontally
#     print(i,end="")

# ----------------------------------------------------->

# for i in range(3):
#     for j in range(4):
#         print("*",end="")
#     print() # for line break after inner loop run one time 

# -------------------------------------------------------------------------->

# for i in range(4):
#     for j in range(i+1): # i+1  takes value of i  and add 1 . inner loop start from 0+1 then 1+1 and 2+1 last 3+1
#         print("*",end="")
#     print() # for line break after inner loop run one time 

# ------------------------------------------------------------------------------>

# for i in range(4):
#     for j in range(3-i): # i+1  takes value of i  and - 1 . inner loop start from 3-0 then 3-1 and last 3-2
#         print("*",end="")
#     print()

