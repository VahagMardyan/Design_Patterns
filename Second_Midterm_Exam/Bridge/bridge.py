from abc import ABC, abstractmethod

# Implementation
class Device(ABC):
    @abstractmethod
    def power(self) -> None:
        pass

    @abstractmethod
    def set_volume(self, v: int) -> None:
        pass

class TV(Device):
    def power(self):
        print("TV on")

    def set_volume(self, v):
        print(f"TV volume {v}")

class Radio(Device):
    def power(self):
        print("Radio on")

    def set_volume(self, v):
        print(f"Radio volume {v}")

class Speaker(Device):
    def power(self):
        print("Speaker on")

    def set_volume(self, v):
        print(f"Speaker volume {v}")

# Abstraction
class RemoteControl:
    def __init__(self, device: Device):
        self.device = device

    def turn_on(self):
        self.device.power()

class AdvancedRemoteControl(RemoteControl):
    def mute(self):
        self.device.set_volume(0)

tv = TV()
remote = AdvancedRemoteControl(tv)
remote.turn_on()
remote.mute()

AdvancedRemoteControl(Radio()).turn_on()
AdvancedRemoteControl(Speaker()).mute()
