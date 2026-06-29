data = []
while True:
    print("\n data analyzer and transformer program")
    print("1. Input Data")
    print("2. Display data")
    print("3. Calculate Factorial")
    print("4. Filter Data")
    print("5. Sort Data")
    print("6. Statistics function")
    print("7. kwargs function")
    print("8. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        def input_data():
            """Input Data Function"""
            print(input_data.__doc__)
            global data
            data = list(map(int, input("Enter numbers: ").split()))
            print("Data Stored:", data)

        input_data()
        
    elif choice == 2:
        print(data)
        def display_data():
            """Display Data"""
            print(display_data.__doc__)
            global data
            
            if not data:
                print("No data found. Please enter data.")
                return
                
            print("Data:", data)
            print("Total:", len(data))
            print("Min:", min(data))
            print("Max:", max(data))
            print("Sum:", sum(data))

        display_data()
        
    elif choice == 3:
        def factorial(n):
            """Recursive Function"""
            if n <= 1:
                return 1
            return n * factorial(n-1)
        def calculate_factorial():
            """Calculate Factorial"""
            print(calculate_factorial.__doc__)
            n = int(input("Enter calculating Number: "))
            print("Factorial =", factorial(n))
        calculate_factorial()
        
    elif choice == 4:
        def filter_data():
             """Filter Data Using Lambda"""
             print(filter_data.__doc__)
             value = int(input("Enter Threshold: "))
             result = list(filter(lambda x: x >= value, data))
             print(result)
        filter_data()

        
    elif choice == 5:
        def sort_data():
            """Sorting Data"""
            print(sort_data.__doc__)
            print("1. Ascending")
            print("2. Descending")
            
            choice = int(input("Enter sorting Choice: "))
            if choice == 1:
                print(sorted(data))
            else:
                print(sorted(data, reverse=True))
        sort_data()

        
    elif choice == 6:
        def statistics(*nums):
            """Statistics Function"""
            return min(nums), max(nums), sum(nums)/len(nums)

        def show_statistics():
            """Display Statistics"""
            print(show_statistics.__doc__)
            mn, mx, avg = statistics(*data)

            print("Minimum =", mn)
            print("Maximum =", mx)
            print("Average =", round(avg, 2))
        show_statistics()
    
    elif choice == 7:
        def kwargs_function():
            """kwargs_function"""
            print(kwargs_function.__doc__)

        def show_info(**kwargs):
            for key , value in kwargs.items():
                print(key, ":", value)
        kwargs_function()
        name = input("Enter name: ")
        age = input("Enter age: ")
        project = input("Enter project: ")
                
        show_info(name=name, age=age, project=project)
      
    elif choice == 8:
        print("EXIT")
        break
    else:
        print("Invalid choice")
