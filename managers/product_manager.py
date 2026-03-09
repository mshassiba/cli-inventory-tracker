class ProductManager:
    def __init__(self, db_manager):
        self._dbm = db_manager
        
    def insert_product(self, name, quantity):
        try:
            with self._dbm.cursor() as cur:
                cur.execute("INSERT INTO products (name, quantity) VALUES (%(name)s, %(quantity)s)", 
                            { "name": name, "quantity": quantity })
                self._dbm.commit()
        except Exception as e:
            raise RuntimeError(f"Failed to insert product: {e}")
            
    def list_products(self):
        try:
            with self._dbm.cursor() as cur:
                cur.execute("SELECT * FROM products;")
                return cur.fetchall()
        except Exception as e:
            raise RuntimeError(f"Failed to list all products !! Error {e}")            
        
    def update_product(self, name, quantity):
        try:
            with self._dbm.cursor() as cur:
                cur.execute("UPDATE products SET quantity = %(quantity)s WHERE name = %(name)s", 
                            { "name": name, "quantity": quantity })
                self._dbm.commit()
        except Exception as e:
            raise RuntimeError(f"Failed to update product !! Error {e}")            
                
    def delete_product(self, name)        :
        try:
            with self._dbm.cursor() as cur:
                cur.execute("DELETE FROM products WHERE name=%(name)s", { "name": name })
                self._dbm.commit()
        except Exception as e:
            raise RuntimeError(f'Failed to delete product !! Error {e}')
    
    def search_products(self, pattern):
        try:
            with self._dbm.cursor() as cur:
                cur.execute("SELECT * FROM products WHERE name ILIKE %(pattern)s", { "pattern": f"%{pattern}%" })
                return cur.fetchall()
        except Exception as e:
            raise RuntimeError(f"Failed to search products in database !! Error {e}")
            
    def product_exists(self, name):
        try:
            with self._dbm.cursor() as cur:
                cur.execute("SELECT EXISTS(SELECT 1 FROM products WHERE name=%(name)s)", { "name": name })
                exists = cur.fetchone()[0]
                return exists
        except Exception as e:
            raise RuntimeError(f"Failed to check if product exists in database !! Error {e}")
            
            
    def delete_all_products(self)        :
        try:
            with self._dbm.cursor() as cur:
                cur.execute("TRUNCATE TABLE products")
                self._dbm.commit()
        except Exception as e:
            raise RuntimeError(f"Failed to delete all products !! Error {e}")
