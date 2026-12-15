
import bcrypt
import os
from getpass import getpass

USER_FILE = "DATA/users.txt"


# Generate a hashed password
def generate_hash(password):
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)

    return hashed.decode("utf-8")


# Check if a password matches the stored hash
def is_valid_hash(password, hashed):
    if len(password.encode("utf-8")) > 72:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# Read existing users from the text file
def read_users():
    users = {}

    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as file:
            for line in file:
                username, hashed = line.strip().split(",")
                users[username] = hashed

    return users


# Register a new user
def register():
    username = input("Enter username: ").strip()
    password = getpass("Enter password: ")

    users = read_users()

    if not username or "," in username:
        print("Invalid username.")
        return

    if username in users:
        print("Username already exists.")
        return

    if len(password) < 8:
        print("Password must have at least 8 characters.")
        return

    if len(password.encode("utf-8")) > 72:
        print("Password is too long.")
        return

    hashed = generate_hash(password)

    os.makedirs("DATA", exist_ok=True)

    with open(USER_FILE, "a") as file:
        file.write(username + "," + hashed + "\n")

    print("Registration successful!")


# Log in an existing user
def login():
    username = input("Enter username: ").strip()
    password = getpass("Enter password: ")

    users = read_users()

    if username in users:
        if is_valid_hash(password, users[username]):
            print("Login successful!")
            print("Welcome,", username)
            return

    print("Incorrect username or password.")


# Main menu
def main():

    while True:
        print("\nWeather Dashboard")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
