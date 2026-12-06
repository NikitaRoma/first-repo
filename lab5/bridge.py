class Device:
    def turn_on(self):
        pass

    def turn_off(self):
        pass


class Tv(Device):
    def turn_on(self):
        print("Телевизор включен")

    def turn_off(self):
        print("Телевизор выключен")


class Speaker(Device):
    def turn_on(self):
        print("Колонка включена")

    def turn_off(self):
        print("Колонка выключена")


class RemoteControl:
    def __init__(self, device: Device):
        self.device = device

    def power_on(self):
        self.device.turn_on()

    def power_off(self):
        self.device.turn_off()


class SmartRemoteControl(RemoteControl):
    def quick_restart(self):
        print("Быстрый перезапуск устройства:")
        self.device.turn_off()
        self.device.turn_on()


tv_remote = RemoteControl(Tv())
tv_remote.power_on()
tv_remote.power_off()

speaker_remote = SmartRemoteControl(Speaker())
speaker_remote.power_on()
speaker_remote.quick_restart()
