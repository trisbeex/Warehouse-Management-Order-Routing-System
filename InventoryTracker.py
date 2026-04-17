import Product as product
import WarehouseGraph as whouse
import Order as ord
import OrderTracker as otracker
import TaskTracker as ttracker


class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    # removes quantity of items from the inventory
    def remove_stock(self, sku, quantity):
        if sku not in self.inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        elif not isinstance(quantity, int):
            print("Quantity must be a number!")
        elif quantity < 1:
            print("Quantity must be a number greater than 0!")
        elif self.inventory[sku].stock < quantity:
            print("Not enough stock!")
        else:
            self.inventory[sku].stock -= quantity

    # adds quantity to the specified item
    def add_stock(self, sku, quantity):
        if sku not in self.inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        elif not isinstance(quantity, int):
            print("Quantity must be a number!")
        elif quantity < 1:
            print("Quantity must be a number greater than 0!")
        else:
            self.inventory[sku].stock += quantity

    # adds a new product to the inventory
    def add_product(self, sku, name, bin, warehouse, stock=0):
        if not isinstance(sku, int):
            print(f'SKU must be a number only! Provided {type(sku).__name__}!')
        elif not isinstance(stock, int) or stock < 0:
            print(f"Stock must be a number equal or greater than 0 only! Provided {type(stock).__name__}!")
        elif not isinstance(name, str):
            print(f"Name must be a string only! Provided {type(name).__name__}!")
        elif bin not in warehouse.warehouse:
            print("Bin not found! Check the Warehouse layout.")
        else:
            self.inventory[sku] = product.Product(sku, name, bin, stock)
            print(f"Successfully added {sku} to inventory.")

    # removes a product from the inventory
    def remove_product(self, sku):
        if sku in self.inventory:
            self.inventory.pop(sku)
        else:
            print("SKU not found!")

    # returns a product by sku
    def get_product(self, sku):
        if not isinstance(sku, int):
            print(f"SKU must be an int only! Provided {type(sku).__name__}!")
        elif sku not in self.inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        else:
            product = self.inventory[sku]
            print(f'SKU: {product.sku}')
            print(f'Name: {product.name}')
            print(f'Bin: {product.bin}')
            print(f'Stock: {product.stock}')
            return product

    # moves a product to a new bin
    def change_bin(self, sku, bin, warehouse):
        if sku not in self.inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        elif bin not in warehouse.warehouse:
            print("Bin not found! Check the Warehouse layout.")
        else:
            self.inventory[sku].bin = bin

    # returns the fastest path to the item
    def find_bin(self, pos, sku, warehouse):
        if sku not in self.inventory:
            print("SKU not found! Check the SKU or add the product using the add_product method.")
        else:
            bin = self.inventory[sku].bin
            warehouse.find_path(pos, bin)
