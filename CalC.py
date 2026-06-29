# def add(n1, n2):
#     return n1+n2

# def subtract(n1, n2):
#     return n1-n2

# def multiply(n1, n2):
#     return n1*n2

# def divide(n1, n2):
#     return n1/n2

# print("Please select an operation to perform: \n"
#       "1. Addition\n"
#       "2. Subtraction\n"
#       "3. Multiplication\n"
#       "4. Division\n")

# sel = int(input("Select Operation (1-4): "))

# n1 = int(input("Enter your first number: "))
# n2 = int(input("Enter your second number: "))

# if sel == 1:
#     print(n1, "+", n2, "=", add(n1, n2))

# elif sel == 2:
#     print(n1, "-", n2, "=", subtract(n1, n2))

# elif sel == 3:
#     print(n1, "*", n2, "=", multiply(n1, n2))

# elif sel == 4:
#     print(n1, "/", n2, "=", divide(n1, n2))

# else:
#     print("Invalid Input")


def addition(n1, n2):
    return n1 + n2

def subtraction(n1, n2):
    return n1 - n2

def multiplication(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

print("Please selct an operation to perform: \n"
      "1. Additon\n"
      "2. Subtraction\n"
      "3.Multipliction\n"
      "4. Division\n")

sel = int(input("Select Operation (1-4):"))

n1 = int(input("Enter your first number: "))
n2 = int(input("Enter your second number: "))

if sel == 1:
    print(n1, "+", n2, "=", addition(n1, n2))

elif sel == 2:
    print(n1, "-", n2, "=", subtraction(n1, n2))

elif sel == 3:
    print(n1, "*", n2, "=", multiplication(n1, n2))

elif sel == 4:
    print(n1, "/", n2, "=", divide(n1, n2))

else:
    print("Invalid Input")

    