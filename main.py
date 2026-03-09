from inventory_manager import InventoryManager

def main_menu():
    print("""
press a to add product
press u to update quantity
press l to list products
press d to delete all records 
press q to quit
          """)

def get_product_info():
    name = str(input("enter product name: "))
    quantity = int(input("enter product quantity: "))
    return name, quantity
    
inventory_manager = InventoryManager()

while True:
    main_menu()
    option = str(input("please enter a valid option: "))
    match option:
        case 'a':
            name, quantity = get_product_info()
            inventory_manager.add_product(name, quantity)
        case 'u':
            name, quantity = get_product_info()
            inventory_manager.update_quantity(name, quantity)
        case 'l':
            inventory_manager.list_products()
        case 'd':
            inventory_manager.delete_all_products()
        case 'q':
            exit()
        case _:
            print("Please enter a valid option !!")