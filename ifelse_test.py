#Student Greading System

#Input Student Information
name=input("Enter Your Name: ")
marks=int(input("Enter Your Number: "))
final_marks=marks
final_name=name
grade= "Grade: A+" if marks>=80 else "Grade: A" if marks>=70 else "Grade: A-" if marks>=60 else "Grade: B" if marks>=50 else "Grade : C" if marks>=40 else "Grade: D" if marks>=33 else "Grade: F"

print("===== Student Result =====")
print("Student Name:", final_name)
print("Total Marks: ", final_marks)
#greading System
if marks <= 100:
    # if marks>=80:
    #     print("Grade: A+")
    # elif marks>=70:
    #     print("Grade: A")
    # elif marks>=60:
    #     print("Grade: A-")
    # elif marks>=50:
    #     print("Grade: B")
    # elif marks>=40:
    #     print("Grade: C")
    # elif marks>=33:
    #     print("Grade: D")
    # else:
    #     print("Grade: F")
    print(grade)
else:
    print("Invalid number!!!")

print("Result: Pass" if marks>=33 else "Result: Fail")