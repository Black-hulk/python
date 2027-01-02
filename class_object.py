class student:
    def __init__(self,name,age, roll, marks):
        self.sname=name
        self.sage=age
        self.sroll=roll
        self.smarks=marks

    def display_info(self):
        print("Name: ", self.sname)
        print("Age: ", self.sage)
        print("Roll: ", self.sroll)
        print("Marks: ", self.smarks)

    def check_pass(self):
        if int(self.smarks)>=40:
            print("Result: Pass")
        else:
            print("Result: Fail")



name=input("Enter Your name: ")
age=input("Enter Your Age: ")
roll=input("Enter Your Roll: ")
marks=input("Enter Your Marks: ")

student1=student(name,age,roll,marks)

student1.display_info()
student1.check_pass()
