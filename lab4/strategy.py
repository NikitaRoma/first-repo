class RouteStrategy:
    def build_route(self, start: str, end: str):
        pass


class CarRoute(RouteStrategy):
    def build_route(self, start: str, end: str):
        print(f"Маршрут на машине из {start} в {end}: по трассе, примерно 35 минут")


class WalkRoute(RouteStrategy):
    def build_route(self, start: str, end: str):
        print(f"Пеший маршрут из {start} в {end}: через парк, примерно 2 часа")


class BusRoute(RouteStrategy):
    def build_route(self, start: str, end: str):
        print(f"Маршрут на автобусе из {start} в {end}: с одной пересадкой, примерно 50 минут")


class Navigator:
    def __init__(self, strategy: RouteStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: RouteStrategy):
        self.strategy = strategy

    def show_route(self, start: str, end: str):
        self.strategy.build_route(start, end)


nav = Navigator(CarRoute())
nav.show_route("Дом", "Университет")

nav.set_strategy(WalkRoute())
nav.show_route("Дом", "Университет")

nav.set_strategy(BusRoute())
nav.show_route("Дом", "Университет")
