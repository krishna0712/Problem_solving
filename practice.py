# here we will practice some basic python concepts and syntax.


ch = "yes"
ch.lower()

while ch == "yes":
    first = int(input("Enter the first number :"))
    second = int(input("Enter the second number :"))
    operator = input("Enter the type of the operator: ")
    if operator == "+":
        print(first + second)
    if operator == "-":
        print(first - second)
    if operator == "*":
        print(first * second)
    if operator == "/":
        print(first / second)
    if operator == "%":
        print(first % second)
    ch = input("Do you want to calculate again ?")
