from device import Device

class Laptop(Device):
    def __init__(self, name, price, stock, warranty_period, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty_period)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def __str__(self):
        return super().__str__() + f" - {self.ram_size}GB RAM, {self.processor_speed}GHz Processor"

    def run_program(self, program_name):
        print(f"Running {program_name} on laptop...")

    def use_keyboard(self):
        print("Typing on the keyboard...")
