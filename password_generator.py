import random
import string

def generate_password(length):
    if length<4:
        return "Password length must be at least 4...."

    #Character Colloction
    uppercase=string.ascii_uppercase
    lowercase=string.ascii_lowercase
    number=string.digits
    special_char="!@#$%&*()"

    combind_char=uppercase + lowercase + number + special_char


    #Ensure at Least One Character from Each Category

    password= [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(number),
        random.choice(special_char)

    ]

    #Fill the Remaining Characters

    for i in range(length-4):
        password.append(random.choice(combind_char))

    #shuffle password

    random.shuffle(password)

    return "".join(password)

#Main Program

print("======== Password Generator ========")

try:
    length=int(input("Enter Your Password Length: "))
    result= generate_password(length)
    print("Your Password: ", result)

except ValueError:
    print("Please enter a valid number!")