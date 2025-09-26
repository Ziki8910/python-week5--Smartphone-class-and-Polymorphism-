# smartphone.py

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in %

    def make_call(self, contact):
        return f"📞 Calling {contact} from {self.model}..."

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        return f"🔋 Battery charged to {self.battery}%"

    def install_app(self, app_name):
        return f"📲 Installing {app_name} on {self.model}..."


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu_power):
        super().__init__(brand, model, storage, battery)
        self.gpu_power = gpu_power

    def play_game(self, game):
        if self.battery > 10:
            self.battery -= 10
            return f"🎮 Playing {game} on {self.model} with high GPU power!"
        else:
            return "⚠️ Battery too low to play games!"
