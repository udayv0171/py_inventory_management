from models.product_model import Product

class ProductService:
    def __init__(self):
        self.products = []


    def add_product(self,product):
        self.products.append(product)
        print("Product Added Sucessfully.")

    def view_product(self):
        if not self.products:
            print("-----------------")
            print("No products found")
            print("-----------------")
            return
        
        for product in self.products:
            print(f"Product ID:",product.product_id)
            print(f"Name:",product.name)
            print(f"Category:",product.category)
            print(f"Price:",product.price)
            print(f"Quantity:",product.quantity)


    def remove_product(self, index):
        if index < 0 or index >= len(self.products):
            print(f"Product at index {index} does not exist.")
            return

        self.products.pop(index)
        print(f"Product removed at index: {index}")

    def edit_product(self,index,product):
        if index < 0 or index >= len(self.products):
            print(f"Product at index{index} does not exsit.")
            return

        self.products[index]=product
        print(f"Product updated at{index}.")
