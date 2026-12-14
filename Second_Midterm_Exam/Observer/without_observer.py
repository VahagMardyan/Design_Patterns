class PhoneDisplay:
    def show(self, t: int):
        print(f"Phone {t} °C")

class WebDisplay:
    def show(self, t: int):
        print(f"Web {t} °C")

class WeatherStation:
    def __init__(self):
        self.phone = PhoneDisplay()
        self.web = WebDisplay()

    def set_temperature(self, t: int):
        self.phone.show(t)
        self.web.show(t)

ws = WeatherStation()
ws.set_temperature(25)
