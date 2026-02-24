print("+ add\n- subtract\n* multiply\n/ divide")

num1 = int(input("Enter the 1st value: "))
num2 = int(input("Enter the 2nd value: "))
ope = input("Enter the operation: ")

if ope == "+":
    print(num1+num2)
elif ope == "-":
    print(num1 - num2)
elif ope == "*":
    print(num1 * num2)
elif ope == "/":
    print(num1/num2)
else:
    print("Invalid operationn")