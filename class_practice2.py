class bankAccount:

    # Constructor
    def __init__(self, name, account_number, balance):
        self.name=name
        self.account_num=account_number
        self.balance=balance

    # Display Account info

    def display_info(self):
        print("\nAccount Holder Name: ",self.name)
        print("Account Number: ",self.account_num)
        print("Account Balance: ",self.balance)


    #diposit balance
    def deposit_balance(self,amount):
        if amount>0:
            self.balance+=amount
            print("\nDeposit Successfully...!")
            print("Deposit Amount: ",amount)
            print("Balance: ",self.balance)

    #withdraw money
    def withdraw(self, money):
        if money<=0:
            print("Invalid Withdraw amount!")
        elif self.balance>=money:
            self.balance-=money
            print("\nWithdraw Successfully!")
            print("Withdraw Mony: ",money)
            print("Balance: ",self.balance)

        else:
            print("Insufficient Balance!")

    #check Balance
    def check_balance(self):
        print("\nYour Balance: ", self.balance)


#initialize data
name=input("Enter Your name: ")
account_number=int(input("Enter Your Account Number: "))
balance=int(input("Input Your Initial Balance: "))

bankAccount1 = bankAccount(name,account_number,balance)


while True:
    print("\n-----Your Bank Account-----")
    print("\n1. Account Info")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Close Account")


    choice=input("Enter Your Choice: ")

    if choice=="1":
        bankAccount1.display_info()

    elif choice == "2":
        amount = int(input("Enter Your Deposite Amount: "))
        bankAccount1.deposit_balance(amount)

    elif choice=="3":
        amount = int(input("Enter Your Withdraw Amount: "))
        bankAccount1.withdraw(amount)

    elif choice=="4":
        bankAccount1.check_balance()

    elif choice=="5":
        break

    else:
        print("\nWrontg Choice !")


