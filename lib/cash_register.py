#!/usr/bin/env python3


class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (100 - self.discount) / 100, 2)
        if isinstance(self.total, float) and self.total.is_integer():
            display_total = str(int(self.total))
        else:
            display_total = str(self.total)
        print(f"After the discount, the total comes to ${display_total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        transaction = self.previous_transactions.pop()
        self.total = round(
            self.total - transaction["price"] * transaction["quantity"], 2
        )
        if self.total == 0:
            self.total = 0.0

        item = transaction["item"]
        quantity = transaction["quantity"]
        removed = 0
        for index in range(len(self.items) - 1, -1, -1):
            if self.items[index] == item and removed < quantity:
                self.items.pop(index)
                removed += 1
