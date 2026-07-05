# class BankAccount:
#     def __init__(self,name,balance=0):
#         self.name = name
#         self.balance = balance
#
#     def deposit(self,amount):
#         self.balance += amount
#
#     def withdraw(self,amount):
#         self.balance -= amount
#
#     def get_balance(self):
#         print(f"{self.name}'s balance>> {self.balance}")
#
# account = BankAccount("Ali", 1000)
# account.deposit(500)
# account.withdraw(200)
# print(account.get_balance())

# class User:
#     def __init__(self, username, email, is_active=False):
#         self.username = username
#         self.email = email
#         self.is_active = is_active
#
#     def login(self):
#         self.is_active = True
#         print(f"{self.username} tizimga kirdi")
#
#     def logout(self):
#         self.is_active = False
#         print(f"{self.username} tizimdan chiqdi")
#
#
# class AdminUser(User):
#     def __init__(self, username, email, is_active=False, can_delete_users=True):
#         super().__init__(username, email, is_active)
#         self.can_delete_users = can_delete_users
#
#     def delete_user(self, user):
#         if self.can_delete_users:
#             print(f"{user.username} o'chirildi")
#         else:
#             print("Sizda ruxsat yo'q")
#
# user = User("ali", "ali@gmail.com")
# admin = AdminUser("admin", "admin@gmail.com")
#
# user.login()
# admin.login()
# admin.delete_user(user)
# admin.logout()

class User:
    def __init__(self,username,password):
        self.username = username
        self.__password = password

    def get_password(self):
        return "*"*len(self.__password)

    def check_password(self,password):
        if password == self.__password:
            return True
        else:
            return False
    def change_password(self,password):
        self.__password = password


a1=User("a","1234wdw")
a1.change_password("1234")
print(a1.get_password())