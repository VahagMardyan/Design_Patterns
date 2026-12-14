class TVRemote:
    def power(self):
        print("TV on")

class TVAdvancedRemote(TVRemote):
    def set_volume(self, v: int):
        print(f"TV volume {v}")

class RadioRemote:
    def power(self):
        print("Radio on")

class RadioAdvancedRemote(RadioRemote):
    def set_volume(self, v:int):
        print(f"Radio volume {v}")

class SpeakerRemote:
    def power(self):
        print("Speaker on")

class SpeakerAdvancedRemote(SpeakerRemote):
    def set_volume(self, v: int):
        print(f"Speaker volume {v}")

TVAdvancedRemote().set_volume(13)
RadioRemote().power()
SpeakerAdvancedRemote().power()
