from abc import ABC, abstractmethod


class Courier(ABC):
    @abstractmethod
    def deliver(self, address: str) -> None:
        pass


class BikeCourier(Courier):
    def deliver(self, address: str) -> None:
        print(f"Велокурьер везет заказ по адресу: {address}")


class CarCourier(Courier):
    def deliver(self, address: str) -> None:
        print(f"Автокурьер везет заказ по адресу: {address}")


class DeliveryService(ABC):
    @abstractmethod
    def create_courier(self) -> Courier:
        pass

    def dispatch(self, address: str) -> None:
        courier = self.create_courier()
        courier.deliver(address)


class FastCityDelivery(DeliveryService):
    def create_courier(self) -> Courier:
        return BikeCourier()


class SuburbanDelivery(DeliveryService):
    def create_courier(self) -> Courier:
        return CarCourier()


if __name__ == "__main__":
    city_delivery = FastCityDelivery()
    city_delivery.dispatch("ул. Ленина, д. 15")

    suburb_delivery = SuburbanDelivery()
    suburb_delivery.dispatch("пос. Сосновый, ул. Лесная, д. 4")