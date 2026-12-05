import mysql.connector

name = input("Enter your name: ")
number = input("Enter your mobile number: ")
address = input("Enter your address: ")
email = input("Enter your email: ")

# print("Name:", name)
# print("Mobile Number:", number)
# print("Address:", address) 


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="riya123",
    database = "gitdemo"
)

cursor = conn.cursor()

query = "INSERT INTO users (name, mobile_number, address, email) VALUES (%s, %s, %s, %s)"
cursor.execute(query, (name, number, address, email))

conn.commit()

print("User information stored successfully!")

cursor.close()
conn.close()

