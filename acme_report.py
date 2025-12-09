import random 
from acme import Product

ADJECTIVES = ['Awesome', 'Shiny', 'Impressive', 'Portable', 'Improved']
NOUNS = ['Anvil', 'Catapult', 'Disguise', 'Mousetrap', '???']

def generate_products(num_products=30):
    products = []
    for _ in range (num_products):
        name = f"{random.choice(ADJECTIVES)} {random.choice(NOUNS)}"
        price = random.randint(5, 100)          # inclusive 5..100
        weight = random.randint(5, 100)         # inclusive 5..100
        flammability = random.uniform(0.0, 2.5) # inclusive-ish float range
        prod = Product(name, price=price, weight=weight, flammability=flammability)
        products.append(prod)
    return products

def inventory_report(products):
    if not products:
        return (0, 0.0, 0.0, 0.0)

    names = [p.name for p in products]
    unique_count = len(set(names))

    total_price = sum(p.price for p in products)
    total_weight = sum(p.weight for p in products)
    total_flammability = sum(p.flammability for p in products)
    n = len(products)

    avg_price = total_price / n
    avg_weight = total_weight / n
    avg_flammability = total_flammability / n

    return (unique_count, avg_price, avg_weight, avg_flammability)

if __name__ == '__main__':
    report = inventory_report(generate_products())
    print(report)