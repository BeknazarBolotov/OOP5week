from smartphone import Smartphone
from laptop import Laptop
from tablet import Tablet
from cart import Cart

def show_devices(devices):
    for i, device in enumerate(devices, 1):
        print(f"{i}. {device}")

def main():
   
    devices = [
        Smartphone("iPhone 13", 999, 10, 24, 6.1, 20),
        Laptop("MacBook Pro", 1999, 5, 12, 16, 2.6),
        Tablet("iPad Pro", 799, 8, 24, "2048x1536", 500),
    ]

    cart = Cart()

    while True:
        print("\n1. Show Devices")
        print("2. Show Cart")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            show_devices(devices)
            device_choice = int(input("Choose a device to add to cart (1-3): ")) - 1
            quantity = int(input(f"Enter quantity of {devices[device_choice].name}: "))
            cart.add_device(devices[device_choice], quantity)
        elif choice == '2':
            cart.print_items()
            print(f"Total: ${cart.get_total_price()}")
        elif choice == '3':
            cart.checkout()
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
