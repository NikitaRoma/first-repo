class WithdrawalRequest:
    def __init__(self, amount: int, pin_ok: bool, balance: int):
        self.amount = amount
        self.pin_ok = pin_ok
        self.balance = balance


class AtmHandler:
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler

    def handle(self, req: WithdrawalRequest):
        if self.next_handler:
            return self.next_handler.handle(req)
        print("Операция завершена")


class PinCheckHandler(AtmHandler):
    def handle(self, req: WithdrawalRequest):
        if not req.pin_ok:
            print("Неверный PIN-код")
            return
        super().handle(req)


class BalanceCheckHandler(AtmHandler):
    def handle(self, req: WithdrawalRequest):
        if req.amount > req.balance:
            print("Недостаточно средств на счете")
            return
        super().handle(req)


class DispenseCashHandler(AtmHandler):
    def handle(self, req: WithdrawalRequest):
        print(f"Выдано {req.amount} руб. Остаток на счете: {req.balance - req.amount} руб.")


pin = PinCheckHandler()
balance = BalanceCheckHandler()
dispense = DispenseCashHandler()

pin.set_next(balance).set_next(dispense)

pin.handle(WithdrawalRequest(3000, True, 10000))
pin.handle(WithdrawalRequest(3000, False, 10000))
pin.handle(WithdrawalRequest(15000, True, 10000))
