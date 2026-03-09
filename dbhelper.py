import mysql.connector

class DBHelper:

    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database ="demo-1"
            )
            self.mycursor = self.conn.cursor()
        except Exception as e:
            print("Error connecting to database:", e)

    def register(self,name,email,password):
        try:
            self.mycursor.execute("INSERT INTO users (id,name, email, password)" \
            " VALUES (%s,%s, %s, %s)", 
            (None, name, email, password))
            self.conn.commit()
        except Exception as e:
            print("Error registering user:", e)
            return False
        return True

    def login(self,email,password):
        try:
            self.mycursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
            user = self.mycursor.fetchone()
            if user:
                return True
            else:
                return False
        except Exception as e:
            print("Error logging in:", e)
            return False    
