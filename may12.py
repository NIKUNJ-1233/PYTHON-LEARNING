stu_grade=input("enter your grade")
if(stu_grade=="a"):
    print("grade A")
else:
    if(stu_grade=="b"):
        print("grade B")
    else:
        if(stu_grade=="c"):
            print("grade C")
        else:
            print("garde D")

grade=input("Enter your grade:")
con_grade_upper=grade.upper()
print(con_grade_upper)
if(con_grade_upper=="A"):
    print("grade a")
elif(con_grade_upper=="B"):
    print("grade b")
elif(con_grade_upper=="C"):
    print("grade c")
else:
    print("pata nahi")


a=int(input("Enter the 1st value\n\t"))

b=int(input("Enter the 2nd value\n\t"))

c=int(input("Enter the 3rd value\n\t"))
if(a>b):
    if(a>c):
        print("a is max",a)
elif(b>a):
    if(b>c):
        print("b is max",b)
    else:
        print("c is max",c)













