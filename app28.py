class Phone:
    def __init__(self, brand, memory, battery):
        self.brand = brand
        self.memory = memory
        self.battery = battery
        self.apps = []

    def info(self):
        print(self.brand)
        print(self.memory)
        print(self.battery)

    def charge(self):
        self.battery = 100
        print("Telefon zaryad boldi")

    def add_app(self, app):
        self.apps.append(app)
        print(app, "ornatildi")

    def show_apps(self):
        for app in self.apps:
            print(app)

    def call(self):
        print("Qongiroq qilinyapti")

    def music(self):
        print("Musiqa qoyildi")

    def game(self):
        print("Oyin ochildi")

    def camera(self):
        print("Kamera ochildi")

    def delete_app(self, app):
        if app in self.apps:
            self.apps.remove(app)
            print(app, "ochirildi")


p1 = Phone("iPhone", 128, 80)

p1.info()
p1.charge()
p1.add_app("Telegram")
p1.add_app("Instagram")
p1.show_apps()
p1.call()
p1.music()
p1.game()
p1.camera()
p1.delete_app("Telegram")