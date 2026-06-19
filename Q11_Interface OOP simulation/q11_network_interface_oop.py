from abc import ABC, abstractmethod

class NetworkDevice(ABC):

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def sendData(self, data):
        pass

    @abstractmethod
    def disconnect(self):
        pass


class Ethernet(NetworkDevice):

    def connect(self):
        print("Ethernet connected via cable")

    def sendData(self, data):
        print("Ethernet sending:", data)

    def disconnect(self):
        print("Ethernet disconnected")


class WiFi(NetworkDevice):

    def connect(self):
        print("WiFi connected wirelessly")

    def sendData(self, data):
        print("WiFi sending:", data)

    def disconnect(self):
        print("WiFi disconnected")


devices = [Ethernet(), WiFi()]

for d in devices:
    d.connect()
    d.sendData("Hello Network")
    d.disconnect()