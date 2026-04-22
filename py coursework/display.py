def display_products(products):
    print(f"\n{'Product':20} {'Brand':15} {'Stock':6} {'Cost Price':10} {'Origin'}")
    print("-" * 70)
    for p in products:
        print(f"{p['name']:20} {p['brand']:15} {p['quantity']:6} {p['cost_price']:10.2f} {p['country']}")
    print("-" * 70)
    print(f"Total Products: {len(products)}")
    


