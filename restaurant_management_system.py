# Restaurant Management System
menu = {}
def add_manu_item(name, price):
    menu[name] = price
    print("Item "+name+" has been added with price "+str(price)+"$")

def view_menu():
    if not menu:
        print("There're not items in menu")
    else:
        print("-----Menu-----")
        for name, price in menu.items():
            print(str(name) +" ---- " +str(price) + "$")

def place_order(item_names):
    order_total = 0
    order_details = []
    for name in item_names:
        if name in menu:
            order_details.append(name, menu[name])
            order_total += menu[name]

def generate_bill(order_details, order_total):
    print("Bill: ")
    for item_name, item_price in order_details:
        print("item name -- " +str(item_price))
    print("total ----" + str(order_total) + "$")

def main() -> None:
    while True:
        print("1. - add menu item")
        print("2. - show menu")
        print("3. - place order")
        print("4. - exit")
        choice = input("Enter your choice")
        if choice == "1":
            name = input("Enter item name")
            price = float(input("Enter its price"))
            add_manu_item(name, price)
        elif choice == "2":
            view_menu()
        elif choice == "3":
            view_menu()
            item_names = input("Enter the item names to order (separated by commas): ").split(",")
            item_names = [name.strip() for name in item_names]
            place_order(item_names)
        elif choice == "4":
            print("Exiting...")
            exit()
        else:
            print("invalid choice...please try again!")

if __name__ == "__main__":
    main()
