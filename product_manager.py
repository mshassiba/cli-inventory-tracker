import sys
import psycopg2.extras

class ProductManager:
    def __init__(self, db_manager):
        self._dbm = db_manager
        self._conn = self._dbm.connection
        
    def insert_product(self, name, quantity):
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("INSERT INTO products (name, quantity) VALUES (%(name)s, %(quantity)s)", 
                            { "name": name, "quantity": quantity })
                conn.commit()
        except Exception as e:
            print(f"Failed to insert product !! {e}")
            sys.exit(1)
            
    def list_products(self):
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("SELECT * FROM products;")
                products = cur.fetchall()
                return products
        except Exception as e:
            print(f"Failed to list all products !! Error {e}")            
            sys.exit(1)
        
    def update_product(self, name, quantity):
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("UPDATE products SET quantity = %(quantity)s WHERE name = %(name)s", 
                            { "name": name, "quantity": quantity })
                conn.commit()
        except Exception as e:
            print(f"Failed to update product !! Error {e}")            
            sys.exit(1)
                
    def delete_product(self, name)        :
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("DELETE FROM products WHERE name=%(name)s", { "name": name })
                conn.commit()
        except Exception as e:
            print(f'Failed to delete product !! Error {e}')
            sys.exit(1)
    
    def search_products(self, pattern):
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("SELECT * FROM products WHERE name ILIKE %(pattern)s", { "pattern": f"%{pattern}%" })
                products = cur.fetchall()
                return products
        except Exception as e:
            print(f"Failed to search products in database !! Error {e}")
            sys.exit(1)
            
    def product_exists(self, name):
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("SELECT EXISTS(SELECT 1 FROM products WHERE name=%(name)s)", { "name": name })
                exists = cur.fetchone()[0]
                return exists
        except Exception as e:
            print(f"Failed to check if product exists in database !! Error {e}")
            sys.exit(1)
            
            
    def delete_all_products(self)        :
        conn = self._conn
        try:
            with conn.cursor(cursor_factory=psycopg2.extras.NamedTupleCursor) as cur:
                cur.execute("TRUNCATE TABLE products")
                conn.commit()
        except Exception as e:
            print(f"Failed to delete all products !! Error {e}")
            sys.exit(1)
