
def create_cart(owner, discount=0):
    cart = {
        "owner": owner,
        "items": [],
        "discount": discount
    }
    return cart

def add_to_cart(cart, name, price, qty):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })

def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total = total + (item["price"] * item["qty"])

    discount = total * cart["discount"] / 100
    final_total = total - discount

    return final_total
def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError:
        print("Tuple cannot be changed")


cart1 = create_cart("Abhi", 10)
add_to_cart(cart1, "Book", 100, 2)
add_to_cart(cart1, "Pen", 20, 3)

cart2 = create_cart("Rahul", 5)
add_to_cart(cart2, "Bag", 500, 1)

print("Cart 1 =", cart1)
print("Cart 2 =", cart2)

print("Cart 1 Total =", calculate_total(cart1))
print("Cart 2 Total =", calculate_total(cart2))

price = (100,)
update_price(price, 200)
