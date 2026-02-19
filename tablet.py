from device import Device

class Tablet(Device):
    def __init__(self, name, price, stock, warranty_period, screen_resolution, weight):
        super().__init__(name, price, stock, warranty_period)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def __str__(self):
        return super().__str__() + f" - {self.screen_resolution} resolution, {self.weight} grams"

    def browse_internet(self):
        print("Browsing the internet on the tablet...")

    def use_touchscreen(self):
        print("Using touchscreen for navigation...")
