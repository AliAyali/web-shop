class Product:
    def __init__(self, sku, name, price):
        self.sku = sku
        self.name = name
        self.price = price
        
    def find_by_name(products, text):
        return [p for p in products if text.lower() in p.name.lower()]# note
# one
# two
# wip 1
# wip 2
# A
# B
# A
# AB
def add_tax(price, rate=0.2):
    return price * (1 + rate)
def apply_discount(price, percent):
    return price * (100 - percent) / 100
class Product:
    def __init__(self, sku, name, price):
        if not sku:
            raise ValueError(sku is required)
        self.sku = sku
        self.name = name
        self.price = price
def search_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]
def format_price(price):
    return fprice: def format_price(price):
    return f Toman
def list_names(products):
    return [p.name for p in products]
