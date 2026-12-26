#variables , if/else , input 

while True:
    print("1. Addition ")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division ")
    print("5. Exit")
    choice = input("Enter the choice:")
    if choice == "5":
        print("exiting...")
        break
    num1 = float(input("Enter the first number :"))
    num2 = float(input("Enter the second number :"))
    
    if choice == "1":
        print(num1+num2)
    elif choice == "2":
        print(num1-num2)
    elif choice == "3":
        print(num1*num2)
    elif choice == "4":
        if num2 == 0:
            print("Division by zero")
        else:
            print(num1/num2)