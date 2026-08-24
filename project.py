print("Welcome to the Pattern Generator and Number Analyzer!\n")

while True:
    print("Select an option: ")
    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a Range of Numbers")
    choice = int(input("Enter your choice: "))

    if (choice == 1):
        pattern = int(input("Enter the number of rows for the pattern: "))

        if (pattern <= 0):
            print("Error: numberr of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, pattern+1):
            for j in range(i):
                print("* ", end="")
            print()

    elif(choice == 2): 
        pattern = int(input("Enter the number of rows for the pattern: "))

        if (pattern <= 0):
            print("Error: number of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, pattern + 1):
            for j in range(pattern - i):
                print(" ", end="")
            for j in range(i):
                print("* ", end="")

            print()


    elif (choice == 3):
        pattern = int(input("Enter the number of rows for the pattern: "))

        if (pattern <= 0):
            print("Error: number of pattern must be positive.")
            continue
        print()
        print("Pattern: ")

        for i in range(1, pattern + 1):
            for j in range(pattern - i):
                print("  ", end="") 
            for j in range(i):
                print("* ", end="")
            print()

    elif(choice == 4):
        print()
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        if(start > end):
            print("Eroor: Start of the range must be less than or equal to the end.")
            continue

        total_sum = 0

        for i in range(start, end+1):
            if(i % 2 == 0):
                print("Number",i,"is Even")
            else:
                print("Number",i,"is Odd")    
                
            total_sum += i
        print("Sum of all numbers from ",start,"to",end,"is:",total_sum)
        print()

        print("Thank you for using the Pattern Generator and Number Analyzer!")

    else:
        print("Error: Invalid choice")   