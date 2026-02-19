class Cart:
    def __init__(self):
        self.items = []  
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            device.reduce_stock(amount)
            self.total_price += device.price * amount
            print(f"Added {amount} x {device.name} to the cart.")
        else:
            print(f"Not enough stock for {device.name}")

    def remove_device(self, device, amount):
        for i, (d, qty) in enumerate(self.items):
            if d == device:
                if qty >= amount:
                    self.items[i] = (d, qty - amount)
                    self.total_price -= d.price * amount
                    print(f"Removed {amount} x {device.name} from the cart.")
                    break
                else:
                    print(f"Not enough quantity of {device.name} in the cart.")
                    break

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        print("Items in your cart:")
        for device, amount in self.items:
            print(f"{device.name} - {amount} x ${device.price} = ${device.price * amount}")

    def checkout(self):
        print("\nCheckout summary:")
        self.print_items()
        print(f"Total price: ${self.get_total_price()}")
        print("Thank you for your purchase!")
        self.items.clear()
        self.total_price = 0
