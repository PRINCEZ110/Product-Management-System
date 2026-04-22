import add
import read
import display


n = True
while n:
        print("\n======= WeCare Store Menu =======")
        print("1. Display Products")
        print("2. Add Product")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            products = read.read_products()
            if products:
                display.display_products(products)
        elif choice == '2':   
               add.add_product()    
        elif choice == '3':
            print("Thank you for using WeCare system. Goodbye!")
            n = False
        else:
            print("Invalid choice. Please try again.")


 