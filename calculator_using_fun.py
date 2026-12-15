# Calculator using function

#function of addtion
def addition(num1, num2):
    return num1+num2


#function of subtraction

def subtraction(num1, num2):
    return num1-num2

#function of multiplication

def multiplication(num1, num2):
    return num1*num2

#function of division

def division(num1,num2):
    if num2==0:
        return "Could not divition by Zero 0 !"
    return num1 / num2

#function modulas

def modulas(num1, num2):
    if num2==0:
        return "Could not modulas of Zero 0 !"
    return num1 % num2

while True:
    print("------- Simple Calculator -------")
    print("1: Addition")
    print("2: Subtraction")
    print("3: Multiplication")
    print("4: Division")
    print("5: Modulus")
    print("6: Exit")

    choice=input("Enter Choice: ")

    if choice==("1","2","3","4","5"):
        continue
       

    elif choice=="6":
        print("Thanks you using the calculator......")
        break
    
    try:
        num1=float(input("Enter First Number: "))
        num2=float(input("Enter Second Number: "))
    except ValueError:
        print("Please enter valid numbers!")
        continue

    if choice=="1":
        result=addition(num1,num2)

    elif choice=="2":
        result=subtraction(num1,num2)

    elif choice=="3":
        result=multiplication(num1,num2)

    elif choice=="4":
        result=division(num1,num2)

    elif choice=="5":
        result=modulas(num1,num2)

    print("Result: ", result)