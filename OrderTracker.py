from collections import deque
import Order as odr


class OrderTracker:

    def __init__(self):
        self.order_queue = deque()
        self.order_num = 1

    # adds an order to the queue and decrements the inventory
    # if an order goes below 10 we order more
    def add_order(self, order):
        if isinstance(order, odr.Order):
            order.order_num = self.order_num
            self.order_queue.append(order)
            self.order_num += 1
        else:
            print("Not a valid order object!")

    # displays the order
    def serve_order(self, inventory_tracker):
        if self.order_queue:
            curr_order = self.order_queue.popleft()
            print(f'Order Number {curr_order.order_num}')
            for product, quantity in curr_order.products.items():
                print(f'SKU: {product}')
                print(f'Name: {inventory_tracker.inventory[product].name}')
                print(f'Quantity: {quantity}')
                print(f'Bin: {inventory_tracker.inventory[product].bin}')

            return curr_order

        else:
            print("Order queue is empty!")

    def view_order(self):
        if self.order_queue:
            print(self.order_queue[-1].products)
        else:
            print("Order queue is empty!")

    def requeue(self):
        if self.order_queue:
            curr_order = self.order_queue.popleft()
            self.order_queue.append(curr_order)
        else:
            print("Order queue is empty!")


