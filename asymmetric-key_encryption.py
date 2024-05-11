import rsa

public_key, private_key = rsa.newkeys(717)

def key_encode(password):
    key = rsa.encrypt(password.encode(), public_key)
    password = password + str(key)
    return password

def add_data():
    person = input("person: ")
    passw = input("passw: ")
    with open("persons.txt", 'a') as file:
        passw = key_encode(passw)
        file.write(person + "|" + passw + "\n")

def view():
    with open("persons.txt", 'r') as file:
        for line in file.readlines():
            #line = line.rstrip()
            user, password = line.split("|")
            print(user, "|", password)

def main():
    while True:
        choice = input("add / view / q? ")
        if choice == 'add':
            add_data()
        elif choice == 'view':
            view()
        elif choice == 'q':
            break  # to exit from loop
        else:
            print("Invalid choice")
            continue

if __name__ == "__main__":
    main()
