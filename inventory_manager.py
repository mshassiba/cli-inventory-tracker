import os
from product import Product

FILE = 'database.txt'

class InventoryManager:
    def __init__(self):
        self.__db = self.__load_db()

    def add_product(self, name, quantity):
        if name in self.__db:
            print('product already exists')
            return
        self.__db[name] = Product(name, quantity)
        self.__save_db()
        print('product added successfully')
        

    def update_quantity(self, name, quantity):
        found = False
        if name in self.__db:
            self.__db[name].quantity = quantity
            found = True

        if not found:
            print("no product has been found")
            return

        print("update quantity successfully")
        self.__save_db()

    def list_products(self):
        output = ""
        for p in self.__db.values():
            output += f"{p.name}: {p.quantity}\n"
        print("\n" + output if output else "\nNo Available Products\n")
    
    def delete_all_products(self):
        self.__db = {}
        self.__save_db()

    def __load_db(self):
        db = {}
        if not os.path.exists(FILE):
            return db
        with open(FILE, 'r') as f:
            for line in f:
                if line.strip():
                    # line format
                    # name:quantity
                    name, quantity = line.strip().split(':')
                    db[name] = Product(name, int(quantity))
        return db

    def __save_db(self):
        with open(FILE, 'w') as f:
            for p in self.__db.values():
                f.write(f"{p.name}:{p.quantity}\n")
