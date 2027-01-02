class bankAccount:

    # Constructor
    def __init__(self, name, account_number, balance):
        self.name=name
        self.account_num=account_number
        self.balance=balance

    #diposit balance
    def deposit_balance(self,amount):
        if amount>0:
            self.balance+=amount
            print("Deposit Successfully...!")
            print("Deposit Amount: ",amount)
            print("Balance: ",self.balance)

    #withdraw money
    def withdraw(self, money):
        if money<=0:
            print("Invalid Withdraw amount!")
        elif self.balance>=money:
            self.balance-=money
            print("Withdraw Successfully!")
            print("Withdraw Mony: ",money)
            print("Balance: ",self.balance)

        else:
            print("Insufficient Balance!")

    #check Balance
    def check_balance(self):
        print("Your Balance: ", self.balance)


    while True:
        pass