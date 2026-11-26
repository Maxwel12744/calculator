import mymath as mm
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
def operator(a, b):
    print("Select operation:")
    print("1. Add");
    print("2. Subtract")
    print("3. Multiply");
    print("4. Divide")
    choice = input("Enter choice (1/2/3/4): ");
    if choice == '1':
        return mm.add(a, b)
    elif choice == '2':
        return mm.subtract(a, b)
    elif choice == '3':
        return mm.multiply(a, b)
    elif choice == '4':
        return mm.divide(a, b)
    else:
        raise ValueError("Invalid operation selected.");
operator(a, b)        
print("Sum:", mm.add(a, b))
print("Difference:", mm.subtract(a, b))
print("Product:", mm.multiply(a, b))
print("Quotient:", mm.divide(a, b))