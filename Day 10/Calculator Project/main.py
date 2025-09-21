import art

def add(n1, n2):
    return (n1 + n2)
def subtract(n1, n2):
    return (n1- n2)
def multiply(n1, n2):
    return (n1* n2)
def divide(n1, n2):
    return (n1/ n2)

operations= {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    print(art.logo)
    wish_to_continue = True
    first_num= float(input("enter the first number: "))

    while wish_to_continue:
        for symbol in operations:
            print(symbol)
        operate= input("enter the operator : ")
        second_num= float(input("enter the second number: "))

        result =  (operations[operate] (first_num,second_num))
        print(result)

        continue_or_not= input("type yes if you wish to continue working with the previous result, else no: ")
        if continue_or_not.lower()== "yes":
            first_num = result
        else:
            wish_to_continue= False
            print(result)
            print("\n"*20)
            calculator()

calculator()

