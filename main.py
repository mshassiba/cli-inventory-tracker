from inventory_manager import InventoryManager

def main_menu():
    print("""
press a to add product
press u to update quantity
press l to list products
press s to search for products
press o to delete a product
press d to delete all records 
press q to quit
          """)

def get_product_info():
    name = str(input("enter product name: "))
    while True:
        try:
            quantity = int(input("enter product quantity: "))
            break
        except:
            print('quantity must be a number !!')
    return name, quantity

def get_search_pattern():
    return str(input("enter search pattern: "))
    
def get_product_name():
    return str(input("enter product name: "))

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
        case 's':
            pattern = get_search_pattern()
            inventory_manager.search_product(pattern)
        case 'o':
            name = get_product_name()
            inventory_manager.delete_product(name)
        case 'd':
            inventory_manager.delete_all_products()
        case 'q':
            exit()
        case _:
            print("Please enter a valid option !!")