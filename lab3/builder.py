class CustomPizza:
    def __init__(self):
        self.dough = "обычное"
        self.sauce = "томатный"
        self.toppings = []

    def __str__(self) -> str:
        toppings_str = ", ".join(self.toppings) if self.toppings else "без добавок"
        return f"Кастомная пицца (тесто: {self.dough}, соус: {self.sauce}, начинка: {toppings_str})"


class CustomPizzaBuilder:
    def __init__(self):
        self.pizza = CustomPizza()

    def set_dough(self, dough: str) -> "CustomPizzaBuilder":
        self.pizza.dough = dough
        return self

    def set_sauce(self, sauce: str) -> "CustomPizzaBuilder":
        self.pizza.sauce = sauce
        return self

    def add_topping(self, topping: str) -> "CustomPizzaBuilder":
        self.pizza.toppings.append(topping)
        return self

    def build(self) -> CustomPizza:
        return self.pizza


if __name__ == "__main__":
    pizza = (
        CustomPizzaBuilder()
        .set_dough("сырный борт")
        .set_sauce("барбекю")
        .add_topping("курица")
        .add_topping("халапеньо")
        .build()
    )
    print(pizza)