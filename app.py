import sys
from dbhelper import DBHelper

class Flipkart:

    def __init__(self):
        # connect to DB
        self.db = DBHelper()
        self.menu()

    def menu(self):   

        user_input = input(
            '''
Welcome to Flipkart!
Please select an option:
1. Enter 1 to register
2. Enter 2 to login
3. Press Anything to Exit
            '''
        )
        if user_input == '1':
            self.register()
        elif user_input == '2':
            self.login()
        else:
            print("Thank you for visiting Flipkart. Goodbye!") 
            sys.exit()

    def register(self):
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
 
        response =  self.db.register(name, email, password)
        if response:
            print("Registration successful!")
        else:
            print("Registration failed. Please try again.")
            self.menu()

    def login(self):
        email = input("Enter your email: ")
        password = input("Enter your password: ")

        response = self.db.login(email, password)
        if response:
            print("Login successful! Welcome to Flipkart!")
        else:
            print("Login failed. Please check your credentials and try again.")
            self.menu()

obj = Flipkart()


