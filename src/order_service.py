from src.order import Order
from src.order_item import OrderItem
from src.product import Product


class OrderService:
    def __init__(self):
        pass

    def create_order(self, items: list) -> Order:
        order = Order()
        for item_data in items:
            product = Product(
                name=item_data['productName'],
                unit_price=item_data['unitPrice'],
                category=item_data.get('category')
            )
            order_item = OrderItem(product, item_data['quantity'])
            order.add_item(order_item)
        return order

    def calculate_order(self, order: Order) -> Order:
        # 計算訂單總額與促銷優惠
        original_amount = 0
        total_amount = 0

        for item in order.items:
            item_original_amount = item.product.unit_price * item.quantity
            original_amount += item_original_amount

            # 促銷邏輯：每 10 件相同商品享 20% 折扣
            discounted_sets = item.quantity // 10  # 有幾組 10 件
            remaining_items = item.quantity % 10   # 剩餘不足 10 件的數量

            # 有折扣的項目金額（打 8 折）
            discounted_amount = discounted_sets * 10 * item.product.unit_price * 0.8
            # 原價項目金額
            regular_amount = remaining_items * item.product.unit_price

            item_total = discounted_amount + regular_amount
            total_amount += item_total

        order.original_amount = original_amount
        order.discount = original_amount - total_amount
        order.total_amount = total_amount

        return order
