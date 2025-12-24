from behave import given, when, then
from src.order_service import OrderService


@given('For every 10 identical products:')
def step_given_discount_rule(context):
    # 設定促銷規則：每 10 件相同商品
    context.discount_rule = "every_10_identical"


@given('10 different products')
def step_given_different_products_rule(context):
    # 設定促銷規則：10 件不同商品
    context.discount_rule = "10_different"


@when('a customer places an order with:')
def step_when_place_order(context):
    # 從 context.table 讀取訂單資料
    order_items = []
    for row in context.table:
        item = {
            'productName': row['productName'],
            'quantity': int(row['quantity']),
            'unitPrice': float(row['unitPrice'])
        }
        if 'category' in row.headings:
            item['category'] = row['category']
        order_items.append(item)

    # 使用 OrderService 建立並計算訂單
    context.order_service = OrderService()
    context.order = context.order_service.create_order(order_items)
    context.order = context.order_service.calculate_order(context.order)


@then('the order summary should be:')
def step_then_order_summary(context):
    for row in context.table:
        if 'totalAmount' in row.headings:
            expected_total = float(row['totalAmount'])
            assert context.order.total_amount == expected_total, \
                f"Expected total_amount {expected_total}, but got {context.order.total_amount}"

        if 'originalAmount' in row.headings:
            expected_original = float(row['originalAmount'])
            assert context.order.original_amount == expected_original, \
                f"Expected original_amount {expected_original}, but got {context.order.original_amount}"

        if 'discount' in row.headings:
            expected_discount = float(row['discount'])
            assert context.order.discount == expected_discount, \
                f"Expected discount {expected_discount}, but got {context.order.discount}"


@then('the customer should receive:')
def step_then_customer_receives(context):
    expected_items = []
    for row in context.table:
        expected_items.append({
            'productName': row['productName'],
            'quantity': int(row['quantity'])
        })

    # 驗證訂單中的商品
    assert len(context.order.items) == len(expected_items), \
        f"Expected {len(expected_items)} items, but got {len(context.order.items)}"

    for i, expected in enumerate(expected_items):
        actual_item = context.order.items[i]
        assert actual_item.product.name == expected['productName'], \
            f"Expected product {expected['productName']}, but got {actual_item.product.name}"
        assert actual_item.quantity == expected['quantity'], \
            f"Expected quantity {expected['quantity']}, but got {actual_item.quantity}"
