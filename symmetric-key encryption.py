from cryptography.fernet import Fernet

def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key # -> return a key

def write_key():
    key = Fernet.generate_key()
    print(key)
    with open("key.key", "wb") as key_file:
         key_file.write(key) # -> generate a key and write it into 'key.key' file.


master_pwd = '++++++++++++++++++' # or could be an input keyboard
key = load_key() + master_pwd.encode()
fer = Fernet(key)

def view():
    with open("passwords.txt", 'r') as file:
        for line in file.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("user: ", user, " ", "password: ",fer.encrypt(passw.encode()))

def add():
    name = input("account name: ")
    pwd = input("pass: ")

    with open("passwords.txt", 'a') as file:
        file.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input("view mode (to view pass) or add mode (to add pass)?")
    if mode == 'q':
        break
    elif mode == 'view':
        view()
    elif mode == 'add':
        add()
    else:
        print("Invalid mode.")
        continue
