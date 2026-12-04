from abc import ABC, abstractmethod


class Pizza(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass


class Drink(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass


class Margherita(Pizza):
    def get_name(self) -> str:
        return "Пицца Маргарита (тонкое тесто)"


class Espresso(Drink):
    def get_name(self) -> str:
        return "Эспрессо"


class Pepperoni(Pizza):
    def get_name(self) -> str:
        return "Пицца Пепперони (пышное тесто)"


class Cola(Drink):
    def get_name(self) -> str:
        return "Кола 0.5л"


class KitchenFactory(ABC):
    @abstractmethod
    def cook_pizza(self) -> Pizza:
        pass

    @abstractmethod
    def pour_drink(self) -> Drink:
        pass


class ItalianKitchenFactory(KitchenFactory):
    def cook_pizza(self) -> Pizza:
        return Margherita()

    def pour_drink(self) -> Drink:
        return Espresso()


class AmericanKitchenFactory(KitchenFactory):
    def cook_pizza(self) -> Pizza:
        return Pepperoni()

    def pour_drink(self) -> Drink:
        return Cola()


def make_combo(factory: KitchenFactory) -> None:
    pizza = factory.cook_pizza()
    drink = factory.pour_drink()
    print(f"Комбо-набор: {pizza.get_name()} + {drink.get_name()}")


if __name__ == "__main__":
    make_combo(ItalianKitchenFactory())
    make_combo(AmericanKitchenFactory())