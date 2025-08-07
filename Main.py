def swap(a,b):
    a=a^b
    b=a^b
    a=a^b
    print(f"After swapping: a={a}\nb={b}")
a=int(input("enter the first number:  "))
b=int(input("enter the second number:  "))
swap(a,b)