import art
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

def calculator():
    print(art.logo)
    cont = True
    f_num = int(input("What is the first number?: "))
    while cont:
        operator = input("+\n-\n*\n/\nPick an operation: ")
        n_num = int(input("What is the next number?: "))
        operations = {"+": add(f_num, n_num),
                      "-": subtract(f_num, n_num),
                      "*": multiply(f_num, n_num),
                      "/": divide(f_num, n_num)}
        answer = operations[operator]
        print(f"{f_num} {operator} {n_num} = {answer}")
        y_n = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation")
        f_num = answer
        if y_n == 'n':
            cont = False
            print("\n" * 25)
            calculator()
calculator()