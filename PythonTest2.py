choice = input(str("Please enter operation Add/Sub/Div/Mul"))

if choice == "Add":
    def add(a, b) :
        return(a + b)

    try:
        a,b = eval(int(input("Please enter 2 numbers using comma")))
    except ValueError:
        ("Please enter a Integer number")
    result = add(a, b)
    print("Sum is ",result)
    
elif choice == "Sub":
    def sub(a, b) :
            return(a - b)
    
    try:
        a,b = eval(int(input("Please enter 2 numbers using comma")))
    except ValueError:
        ("Please enter a Integer number")
    result = sub(a, b)
    print("result is ",result)

elif choice == "Mul":
    def mul(a, b):
            return(a * b)
    
    try:
        a,b = eval(int(input("Please enter 2 numbers using comma")))
    except ValueError:
        ("Please enter a Integer number")
    result = mul(a, b)
    print("result is ",result)

elif choice == "Div":
    def div(a, b):
            return(a / b)
    
    try:
        a,b = eval(int(input("Please enter 2 numbers using comma")))
    except ValueError:
        ("Please enter a Integer number")
    result = div(a, b)
    print("result is ",result)










