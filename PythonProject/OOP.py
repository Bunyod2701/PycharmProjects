class Bank:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
        else:
            print("You cannot deposit negative amounts")
    def withdraw(self,amount):
        if amount>0 and self.balance>=amount:
            self.balance-=amount
        else:
            print("You cannot withdraw negative amounts")
    def show_info(self):
        print(f'Owner: {self.owner}')
        print(f'Balance: {self.balance}$')

owner1=Bank("Bunyod",500)
owner2=Bank("Zahiriddin",700)
owner3=Bank("Abdurahmon",600)

owner2.withdraw(amount=200)
owner2.show_info()
