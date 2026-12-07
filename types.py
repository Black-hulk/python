#Student Information Program


#Student Personal information

name=input("Enter Your Name: ")
fatherName=input("Enter Your Fathers Name: ")
motherName=input("Enter Your Mothers Name: ")
age=int(input("Enter Your Age: "))
address=input("Enter Your Address: ")
gender="Female"
isMarried=True
personal_information=[name,age,fatherName,motherName,address,gender,isMarried]

#Student Academic Information

studentId=int(input("Enter Your ID: "))
depertment=input("Enter Your Depertment: ")
semester=input("Enter Your Semester: ")
cgpa=float(input("Enter Your CGPA: "))
academic_informatiom=[studentId,depertment,semester,cgpa]

#Student Status

is_student=False


#Display Student Information


#Print Personal Information
print("===== Student Personal Information =====")


print(name)
print(age)
print(fatherName)
print(motherName)
print(address)
print(gender)
print(isMarried)

print("---------------------------------------------")


#print Academic Information
print("===== Student Academic Status =====")

print(studentId) 
print(depertment) 
print(semester)
print(cgpa)



#Print Student Status
print("===== Student Current Status =====")

print(is_student)



#Check Data type

print(type(name))
print(type(fatherName))
print(type(motherName))
print(type(age))
print(type(address))
print(type(gender))
print(type(isMarried))
print(type(personal_information))