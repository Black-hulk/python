fruits=("apple", "mango", "orange", "apple", "Bangi")
numbers1={10,20,11,23,25,20,50}
numbers2={20,52,50,65,11,70,75}
student_list=["rahim","karim","nita","rahim"]
remove_duplicate=[]
print("First Fruit Name: ",fruits[0])
print("First Last Name: ",fruits[-1])
print("Apple count", fruits.count("apple"))

print("Union", numbers1|numbers2)
print("Union", numbers1 & numbers2)
print(numbers1)

for student in student_list:
    if student not in remove_duplicate:
        remove_duplicate.append(student)


print("Original Students",remove_duplicate)
