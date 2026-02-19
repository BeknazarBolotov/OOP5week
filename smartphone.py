from device import Device

class Smartphone(Device):
    def __init__(self, name, price, stock, warranty_period, screen_size, battery_life):
        super().__init__(name, price, stock, warranty_period)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def __str__(self):
        return super().__str__() + f" - {self.screen_size} inch screen, {self.battery_life} hours battery"

    def make_call(self):
        print("Making a call...")

    def install_app(self, app_name):
        print(f"Installing {app_name}...")
