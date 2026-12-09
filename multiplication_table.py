#multilication table
multiplication_num=int(input("Enter Multiplication Table Number"))

i=1

if multiplication_num <=20:
    # while i<=10:
    #     result=multiplication_num*i
    #     print(multiplication_num, "x", i, "=", result)

    #     i+=1
    for i in range(1,11):
        result=multiplication_num*i
        print(multiplication_num, "x", i, "=", result)

else:
    print("The Number Out of Range ")