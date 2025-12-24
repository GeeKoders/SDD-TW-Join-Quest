from typing import List
from src.order_item import OrderItem


class Order:
    def __init__(self):
        self.items: List[OrderItem] = []
        self.original_amount = 0
        self.discount = 0
        self.total_amount = 0

    def add_item(self, item: OrderItem):
        self.items.append(item)
