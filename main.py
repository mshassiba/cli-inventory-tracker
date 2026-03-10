from managers.inventory_manager import InventoryManager
from managers.db_manager import DBManager
from utils.logger import logger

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

def get_search_pattern():
    while True:
        pattern = str(input("enter search pattern: ")).strip()
        if pattern:
            break
        else:
            print('Pattern must be a string !!')
    return pattern
    
def get_product_name():
    while True:
        name = str(input("enter product name: ")).strip()
        if name:
            break
        else:
            print('Name must be string !!')
    return name

def get_product_quantity():
    while True:
        try:
            quantity = int(input("enter product quantity: "))
            if quantity >= 0:
                break
            else:
                print("Quantity cannot be negative !!")
        except ValueError as e:
            print("quantity must be a valid integer number !!")
    return quantity

def get_product_info():
    name = get_product_name()
    quantity = get_product_quantity()
    return name, quantity

def cli():
    db_manager = DBManager()
    inventory_manager = InventoryManager(db_manager)
    try:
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
                    exit(0)
                case _:
                    print("Please enter a valid option !!")
    finally:
        db_manager.close()
        
if __name__ == "__main__":              
    try:
        cli()
    except Exception as e:
        logger.error(f"Error: {e}")
        print("Error has happened !! check logs !!")
        exit(1)
