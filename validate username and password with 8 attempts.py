# Program to validate username and password with 8 attempts

correct_username = "admin"
correct_password = "12345"

attempts = 0
max_attempts = 8

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        attempts += 1
        print(f"Invalid credentials. Attempts left: {max_attempts - attempts}")
else:
    print("Maximum attempts reached.")