class Product:
    def __init__(self, product_id:int, name:str, category:str ,price:float, quantity:int ):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


    def display_product(self):
        print(f"Product ID:{self.product_id} Name:{self.name} Category:{self.category} Price:{self.price} Quantity:{self.quantity}")