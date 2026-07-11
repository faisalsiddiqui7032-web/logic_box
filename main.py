print("Welcome to pattern generator and number analyzer")
while True:
    print("\n 1. Generate pattern")
    print(" 2. Analyze numbers")
    print(" 3. Exit")
    choice = int(input("Enter your choice : "))
    if choice == 1:
        rows = int(input("Enter number of rows: ")) 
        if rows <= 0:
            print("invalid row count")
            continue
        for i in range(1, rows + 1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == 2:
        start = int(input("Enter start number: "))
        end = int(input("Enter end number: "))
        
        if start > end:
            print("Invalid range")
            continue
        total = 0
        for i in range(start, end + 1):
            
            if i % 2 == 0:
                print(i, "is even")
            else:
                print(i, "is odd")
            total = total + i
        print("Sum of all numbers =", total)

        
    elif choice == 3:
        print("Exiting the program")
        break
    else:
        print("Invalid choice")