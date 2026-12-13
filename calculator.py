
choice="yes"

while choice=="yes":

    print("MY CALCULATOR \n")
    print("1. ADDITION")
    print("2. SUBTRACTION")
    print("3. MULTIPLICATION")
    print("4. DIVISION")

    choice=int(input("enter choice (1-4):"))
    a=int(input("enter your first num:"))
    b=int(input("enter your second num:"))

    if choice==1:
        print("results:",a+b)
    elif choice==2:
        print("results:", a-b)
    elif choice==3:
        print("results:",a*b)
    elif choice==4:
        if b==0:
            print("division by zero error!")
        else: 
            print("results:", a/b)
    else:
        print("INVALID CHOICE!!")
    choice=input(' do u wanna continue? (yes/no):').strip().lower()

print("thankyou")
