def read_products(filename='product.txt'):
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
        products = []
        for line in lines:
            name, brand, quantity, cost_price, country = line.strip().split(', ')
            products.append({
                'name': name,
                'brand': brand,
                'quantity': int(quantity),
                'cost_price': float(cost_price),
                'country': country,
            })
        return products
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
        return []
