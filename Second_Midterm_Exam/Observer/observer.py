from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, t: int):
        pass

class PhoneDisplay(Observer):
    def update(self, t):
        print(f"Phone {t} °C")

class WebDisplay(Observer):
    def update(self, t):
        print(f"Web {t} °C")

class WeatherStation:
    def __init__(self):
        self.observers: list[Observer] = []

    def attach(self, o: Observer):
        self.observers.append(o)

    def detach(self, o: Observer):
        self.observers.remove(o)

    def _notify(self, t: int):
        for o in self.observers:
            o.update(t)

    def set_temperature(self, t: int):
        self._notify(t)

station = WeatherStation()
station.attach(PhoneDisplay())
web = WebDisplay()
station.attach(web)
station.set_temperature(12)
# Phone 12 °C
# Web 12 °C
station.detach(web)
station.set_temperature(15)
# Phone 15 °C
