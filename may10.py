a,b,c=12,13,14
print("a=",a)

x=5
y=2
z=x+y
print(f"addition={z}")
z=x-y
print(f"substraction={z}")
z=x*y
print(f"multiplication={z}")
z=x**y
print(f"x to power y={z}")
z=x/y
print(f"divide={z}")
z=x//y
print(f"floor={z}")
z=x%y
print(f"remainder={z}")

# Assignment operator
x=10
print(x)
x+=2 #x=x+2
print(x)
x-=4
print(x)
x%=3
print(x)
x*=10
print(x)
x**=3
print(x)
x/=10
print(x)
x//=10
print(x)

# Comparision operator

a=10
b=20
c=a==b
print(c)
c=a>=b
print(c)
c=a<=b
print(c)
c=a!=b
print(c)
c=a>b
print(c)
c=a<b
print(c)


# Conditional statement

a=int(input("Enter the age"))
#y=int(a) need to typecast since without giving int inside a variable it will think of it as a string 
# but above method help us to not use this method so use above method
if(a>=18):
    print("vote")
else:
    print("not vote")


















