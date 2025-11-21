# while True:
#     a = input("Write the first number ")
#     if a == "over":
#         break
#     else:
#         a = int(a)
#     b = input("Now write the second number ")
#     if b == "over":
#         break
#     else:
#         b = int(b)
#     while True:
#         operation = input("Do u want to add, subtract, mupltiply or divide the two numbers stated earlier ")
#         if operation.lower() == "add":
#             print(f"The sum of {a} and {b} is {a+b}")
#             break
#         elif operation.lower() == "subtract":
#             print(f"The difference of {a} and {b} is {a-b}")
#             break
#         elif operation.lower() == "multiply":
#             print(f"The product of {a} and {b} is {a*b}")
#             break
#         elif operation.lower() == "divide":
#             print(f"The quotient of {a} and {b} is {a/b}")
#             break
#         else:
#             print("Only answer with either 'add', 'subtract', 'multiply' or 'divide' please!")

def operation():
    while True:
        numbers = input("Operate the number of your choice\n> ")
        ele = numbers.replace(" ", "")
        elements = []
        for i in ele:
            elements.append(i)
        # print(type(elements))
        if len(elements) <= 2:
            print(
                "The operation require two numbers and an operating sign to complete successfully.")
        elif elements[1] == "+":
            answer = f"the sum of {elements [0]} and {elements [2]} is {int(elements[0])+int(elements[2])}"
            print(answer)
        elif elements[1] == "-":
            answer = f"the difference of {elements [0]} and {elements [2]} is {int(elements[0])-int(elements[2])}"
            print(answer)
        elif elements[1] == "*":
            answer = f"the product of {elements [0]} and {elements [2]} is {int(elements[0])*int(elements[2])}"
            print(answer)
        elif elements[1] == "/":
            answer = f"the quotient of {elements [0]} and {elements [2]} is {int(elements[0])/int(elements[2])}"
            print(answer)
        elif numbers == "done" or numbers == "over":
            print("Thank You!")
            break
        else:
            print("Something went wrong!")


operation()
