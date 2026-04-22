def add_product():
    name = input("Enter product name: ")
    brand = input("Enter brand name: ")
    quantity = input("Enter quantity: ")
    price = input("Enter price: ")
    country = input("Enter country name: ")

    product_info = f"{name},{brand},{quantity},{price},{country}"

    with open("code/products.txt", "a") as file:
        file.write(product_info + "\n")

    print("Product added successfully!")





