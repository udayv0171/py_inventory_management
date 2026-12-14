from services.product_services import ProductService
from models.product_model import Product

product_service = ProductService()

def show_menu():

    choice = 0
    print("1. Add Product")
    print("2. View Products")
    print("3. Remove Product")
    print("4. Edit Product")
    print("5. Exit")

    while choice != 5:

        choice = int(input("Enter your choice: "))

        if choice == 1:

            product_id = int(input("Enter Product ID: "))
            name = input("Enter Name: ")
            category = input("Enter Category: ")
            price = float(input("Enter Price: "))
            quantity = int(input("Enter Quantity: "))

            product = Product(product_id, name, category, price, quantity)

            product_service.add_product(product)

        elif choice == 2:
            product_service.view_product()

        elif choice == 3:
            user_index=int(input("Enter Index:"))
            product_service.remove_product(user_index)

        elif choice == 4:

            user_index = int(input("Enter Index:"))

            updated_product_id = int(input("Enter Product ID: "))
            updated_name = input("Enter Name: ")
            updated_category = input("Enter Category: ")
            updated_price = float(input("Enter Price: "))
            updated_quantity = int(input("Enter Quantity: "))

            updated_product = Product(updated_product_id,updated_name,updated_category,updated_price,updated_quantity)

            product_service.edit_product(user_index,updated_product)

        elif choice == 5:
            print("Exiting the Inventory Manager....")
        else:
            print("Invalid Choice")
        
show_menu()