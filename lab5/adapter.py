class EuropeanSocket:
    def plug_in(self):
        print("Европейская розетка 220В")


class AmericanPlug:
    def connect_110v(self):
        print("Американская вилка 110В")


class SocketAdapter(EuropeanSocket):
    def __init__(self, american_plug: AmericanPlug):
        self.american_plug = american_plug

    def plug_in(self):
        self.american_plug.connect_110v()
        print("Адаптер преобразует напряжение для розетки 220В")


plug = AmericanPlug()
adapter = SocketAdapter(plug)
adapter.plug_in()
