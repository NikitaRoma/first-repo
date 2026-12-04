from abc import ABC, abstractmethod


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: "Unit") -> None:
        pass


class Moveable(ABC):
    @abstractmethod
    def move(self, dx: int, dy: int) -> None:
        pass


class GameObject(ABC):
    def __init__(self, id: int, name: str, x: int, y: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y


class Unit(GameObject, ABC):
    def __init__(self, id: int, name: str, x: int, y: int, hp: float):
        super().__init__(id, name, x, y)
        self._hp = hp

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, damage: float) -> None:
        self._hp = max(0.0, self._hp - damage)


class Building(GameObject, ABC):
    def __init__(self, id: int, name: str, x: int, y: int, is_built: bool = True):
        super().__init__(id, name, x, y)
        self._is_built = is_built

    def isBuilt(self) -> bool:
        return self._is_built


class Archer(Unit, Attacker, Moveable):
    def __init__(self, id: int, name: str, x: int, y: int, hp: float, damage: float):
        super().__init__(id, name, x, y, hp)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        unit.receiveDamage(self._damage)

    def move(self, dx: int, dy: int) -> None:
        self._x += dx
        self._y += dy


class Fort(Building, Attacker):
    def __init__(self, id: int, name: str, x: int, y: int, damage: float, is_built: bool = True):
        super().__init__(id, name, x, y, is_built)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        unit.receiveDamage(self._damage)


class MobileHome(Building, Moveable):
    def move(self, dx: int, dy: int) -> None:
        self._x += dx
        self._y += dy


MobileHouse = MobileHome


if __name__ == "__main__":
    archer1 = Archer(1, "Лучник 1", 0, 0, 100.0, 25.0)
    archer2 = Archer(2, "Лучник 2", 5, 5, 80.0, 20.0)
    fort = Fort(3, "Крепость", 10, 10, 60.0)
    house = MobileHome(4, "Дом на колесах", 2, 3)

    archer1.move(2, 1)
    house.move(1, 1)
    archer1.attack(archer2)
    fort.attack(archer2)

    print(archer2.getHp(), archer2.isAlive())