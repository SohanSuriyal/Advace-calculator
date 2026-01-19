#In this program you can see history of calculator , you can clear history and calculate to add its equation to file. just write the input what you want to do
a=input("write any one history,clear,calculate: ")
def show_History():
    with open('history.csv' , "r") as f:
        lines=f.readlines()
    try:
        if len(lines)==0:
            print("No History Found!!")
        else:
            for line in lines:
                print(line.strip())
    except FileNotFoundError:
        print("No history file found!")
def clear_history():
    with open("history.csv" , "w") as f:
        pass
        print("History deleted")
def calculate():
    print("\nChoose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter your choice (1/2/3/4): ")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if choice == "1":
        result = a + b
        op = "+"
    elif choice == "2":
        result = a - b
        op = "-"
    elif choice == "3":
        result = a * b
        op = "*"
    elif choice == "4":
        if b == 0:
            print("Cannot divide by zero 😐")
            return
        result = a / b
        op = "/"
    else:
        print("Invalid choice!")
        return

    print(f"Result: {result}")

    with open("history.csv", "a") as f:
        f.write(f"{a} {op} {b} = {result}\n")
if a=="history":
    show_History()
elif a=="clear":
    clear_history()
elif a=="calculate":
    calculate()