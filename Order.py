import TaskTracker as tasker
class Order:
    def __init__(self):
        self.order_num = -1
        #dictionary of skus and quantity of items
        self.products = {}

    def add_product(self, sku, inventory, quantity, task_tracker):
        if not isinstance(task_tracker, tasker.TaskTracker):
            print("Not a valid TaskTracker object!")
        if sku not in inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        elif inventory[sku].stock < quantity:
            #add a stock alert
            task_tracker.add_stock_alert(sku, inventory)
            print("Not enough stock! Check stock alerts.")
        elif not isinstance(quantity, int):
            print(f"Quantity must be a number! Provided {type(quantity).__name__}!")
        else:
            inventory[sku].stock -= quantity
            if sku in self.products:
                self.products[sku] += quantity
            else:
                self.products[sku] = quantity

            if (inventory[sku]).stock < 10:
                task_tracker.add_stock_alert(sku, inventory)
                print("Time to order more. Check stock alerts.")

    #removes a certain number of a product from the order, or the product completely
    def remove_product(self, sku, inventory, quantity=0):
        if sku not in self.products:
            print("Product not in order! Check the SKU.")
        if not isinstance(quantity, int):
            print(f"Quantity must be a number! Provided {type(quantity).__name__}!")
        else:
            if quantity <= 0 or quantity > self.products[sku]:
                inventory[sku].stock += self.products[sku]
                self.products.pop(sku)
            else:
                inventory[sku].stock += quantity
                self.products[sku] -= quantity

    #removes all items from the order and restores inventory
    def cancel_order(self, inventory):
        for sku, quantity in list(self.products.items()):
            inventory[sku].stock += quantity
            self.products.pop(sku)

