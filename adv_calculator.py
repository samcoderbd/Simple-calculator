print("🧮 Sam's Advanced Calculator with History")

history = []

while True:
    print("\nOperations:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. View History")
    print("6. Exit")
    
    choice = input("\nChoose (1-6): ")
    
    if choice == '6':
        print("Thanks for using! See you 💪")
        break
    elif choice == '5':
        print("\nCalculation History:")
        if history:
            for item in history:
                print(item)
        else:
            print("No history yet")
        continue
    
    if choice in ['1', '2', '3', '4']:
        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))
            
            if choice == '1':
                result = num1 + num2
                op = "+"
            elif choice == '2':
                result = num1 - num2
                op = "-"
            elif choice == '3':
                result = num1 * num2
                op = "*"
            elif choice == '4':
                if num2 != 0:
                    result = num1 / num2
                    op = "/"
                else:
                    print("Cannot divide by zero!")
                    continue
            
            print(f"Result: {result}")
            entry = f"{num1} {op} {num2} = {result}"
            history.append(entry)
        except:
            print("Invalid input!")
