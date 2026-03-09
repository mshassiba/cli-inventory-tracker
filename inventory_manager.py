import os
from product import Product
import json
import re

FILE = 'database.json'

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
    
    def search_product(self, pattern):
        matching_product_names = [
            name for name in self.__db.keys() if re.search(pattern, name)
        ]
        
        if len(matching_product_names) == 0:
            print('No matching product names')
            return
        
        output = "Matched Products Keys:\n"
        for name in matching_product_names:
            output += f"{name}\n"
        print(output)
        
    def delete_product(self, name):
        if name not in self.__db:
            print('no matched product')
            return
        del self.__db[name]
        self.__save_db()
        print(f'Product "{name}" deleted successfully')

    def delete_all_products(self):
        self.__db = {}
        self.__save_db()

    def __load_db(self):
        db = {}
        if not os.path.exists(FILE):
            return db
        with open(FILE, 'r') as json_file:
            loaded_data = json.load(json_file)
            for item in loaded_data:                
                db[item.get("name")] = Product(item.get("name"), int(item.get("quantity")))
        return db

    def __save_db(self):
        with open(FILE, 'w') as json_file:
            data = [
                { "name": p.name, "quantity": p.quantity } for p in self.__db.values()
            ]
            json.dump(data, json_file, indent=4)
