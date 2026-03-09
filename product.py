class Product:
    
    def __init__(self, name, quantity):
        self._name = name
        self._quantity = quantity

    @property
    def quantity(self):
        return self._quantity
    
    @quantity.setter
    def quantity(self, quantity):
        self._quantity = quantity if quantity > 0 else 0

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        self._name = name