class student:
    def __init__(self,name,age, roll, marks):
        self.sname=name
        self.sage=age
        self.sroll=roll
        self.smarks=marks

student1=student("Rajib", 25, 101, 85)
student2=student("rony", 26, 102, 85)


print("student1")
print("Name: ", student1.sname)
print("Age: ", student1.sage)
print("Roll: ", student1.sroll)
print("Marks: ", student1.smarks)


print("student2")
print("Name: ", student2.sname)
print("Age: ", student2.sage)
print("Roll: ", student2.sroll)
print("Marks: ", student2.smarks)
