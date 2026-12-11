class Product:
    def __init__(self,product_id:int, name: str, category: str, price: float, quantity: int):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print(f"Proudct ID:{self.product_id} Name:{self.name} Category:{self.category} Price:{self.price} Quantity:{self.quantity}")


product1=Product(1234,"Dove","Soap",40,1)
product2=Product(1235,"Pears","Soap",60,12)

product1.display_product()
product1.quantity=15
product1.display_product()
product2.display_product()