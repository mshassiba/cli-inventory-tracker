from db_manager import DBManager
from product_manager import ProductManager

class InventoryManager:
    def __init__(self, db_manager):
        self._dbm = db_manager
        self._product_manager = ProductManager(self._dbm)

    def add_product(self, name, quantity):
        if self._product_manager.product_exists(name):
            print('product already exists')
            return
        self._product_manager.insert_product(name, quantity)
        print('product added successfully')
        

    def update_quantity(self, name, quantity):
        found = False
        if self._product_manager.product_exists(name):
            self._product_manager.update_product(name, quantity)
            found = True

        if not found:
            print("no product has been found")
            return

        print("update quantity successfully")

    def list_products(self):
        products = self._product_manager.list_products()
        output = ""
        for p in products:
            output += f"{p.name}: {p.quantity}\n"
        print("\n" + output if output else "\nNo Available Products\n")
    
    def search_product(self, pattern):
        matching_products = self._product_manager.search_products(pattern)
        
        if len(matching_products) == 0:
            print('No matching product names')
            return
        
        output = "Matched Products Keys:\n"
        for p in matching_products:
            output += f"{p.name}\n"
        print(output)
        
    def delete_product(self, name):
        if not self._product_manager.product_exists(name):
            print('no matched product')
            return
        
        self._product_manager.delete_product(name)
        print(f'Product "{name}" deleted successfully')

    def delete_all_products(self):
        self._product_manager.delete_all_products()
        print(f'All products havew been deleted successfully')
