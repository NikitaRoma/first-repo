class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def save_order(self, order_info: str) -> None:
        self.orders.append(order_info)
        print(f"[DB] Сохранен заказ #{len(self.orders)}: {order_info}")


if __name__ == "__main__":
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    db1.save_order("Пицца Маргарита")
    print(f"Один и тот же объект БД: {db1 is db2}")
    print("Заказы из db2:", db2.orders)