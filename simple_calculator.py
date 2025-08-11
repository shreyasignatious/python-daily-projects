# simple calculator#########################
print("-----CALCULATOR-----")
num1=float(input("ENTER A NUMBER:"))
num2=float(input("ENTER A NUMBER:"))
print("\n---SELECT OPTION---")
print("1.ADD(+)")
print("2.SUB(-)")
print("3.MUL(*)")
print("4.DIV(/)")

choice=input("ENTER YOUR CHOICE(1,2,3,4):")
if choice =="1":
    result=num1 +num2
    print (f"{result}")
elif choice =="2":
    result=num1 - num2
    print (f"{result}")
elif choice == "3":
    result = num1 * num2
    print(f"{result}")
elif choice == "4":
    result = num1 / num2
    print(f"{result}")
elif choice >= "5":
    print(f"enter correct number")