def add(a, b):
    return a + b

if __name__ == "__main__":
    try:
        a = float(input("Enter first number: ").strip())
        b = float(input("Enter second number: ").strip())
    except ValueError:
        print("Invalid input — please enter numeric values.")
    else:
        print("Sum:", add(a, b))


if __name__ == "__main__":
    try:
        a = float(input("Enter first number: ").strip())
        b = float(input("Enter second number: ").strip())
    except ValueError:
        print("Invalid input — please enter numeric values.")
    else:
        print("Sum:", add(a, b))