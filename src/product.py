class Product:
    def __init__(self, name: str, unit_price: float, category: str = None):
        self.name = name
        self.unit_price = unit_price
        self.category = category
