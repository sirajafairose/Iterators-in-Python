#Cart Item Fetcher

class CartIterator:
    def __init__(self, cart_items):
        self.cart_items = cart_items
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self.cart_items:   # empty cart
            raise StopIteration("Cart is empty.")
        if self.index >= len(self.cart_items):  # end of cart
            raise StopIteration
        item = self.cart_items[self.index]
        self.index += 1
        return item


# --- Simulate user cart ---
cart = ["Laptop", "Headphones", "Mouse", "Keyboard"]

print("Reading cart items using for loop:")
for product in CartIterator(cart):
    print(product)

print("\nReading cart items manually with next():")
cart_iter = CartIterator(cart)
while True:
    try:
        print(next(cart_iter))
    except StopIteration:
        break


# --- Test with empty cart ---
print("\nTesting empty cart:")
empty_cart_iter = CartIterator([])
try:
    print(next(empty_cart_iter))
except StopIteration as e:
    print("⚠️", e)
