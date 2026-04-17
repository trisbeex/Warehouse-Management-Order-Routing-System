# Warehouse-Management-Order-Routing-System

This project is a Python-based simulation of a warehouse management system that models how inventory, orders, warehouse layout, and task prioritization interact in a real fulfillment environment.

The system is designed using object-oriented principles and multiple core data structures to reflect realistic warehouse operations such as stock management, order processing, bin routing, and restock task prioritization.


Classes & Functions:

Class: InventoryTracker

Functions: 

remove_stock(sku: int, quantity: int)

This function takes a product SKU and quantity and removes it from the current warehouse stock.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call remove_stock and provide a valid SKU as well as the quantity of decrease.

This function will only run if the SKU provided is in InventoryTracker preventing incorrect/bad SKUs. Additionally the quantity is checked for an int type as well as a number greater than 0 to ensure valid input. If the quantity to be removed is more than the quantity available, the function quantity remains unchanged and informs the user.


add_stock(sku: int, quantity: int)

This function takes a product SKU and quantity and adds it to the current warehouse stock.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call add_stock and provide a valid SKU as well as the quantity of increase.

This function will only run if the SKU provided is in InventoryTracker preventing incorrect/bad SKUs. Additionally the quantity is checked for an int type as well as a number greater than 0 to ensure valid input.


add_product(sku: int, name: str, bin: str, warehouse: WarehouseGraph, stock: int):

This function creates a new product in the inventory.

1. Create or use an InventoryTracker instance
2. Call add_product and provide a SKU, name, bin location, WarehouseGraph object, and an initial stock value if greater than zero.

This function will only run if the SKU provided is an int, stock is an int that is 0 or greater, name is a str, and the bin exists in the warehouse. This ensures the product follows the InventoryTracker's conventions and that the bin location exists. Initial stock qualities are also protected from going below 0.


remove_product(sku: int)

This function removes a product from the InventoryTracker.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call remove_product and provide a valid SKU.

This function will check that the SKU exists in the inventory before applying the operation, if it does not it will inform the user that the SKU does not exist. Adding the product already verifies that the input is otherwise valid.


get_product(sku: int)

This function returns the information of the product associated with the SKU.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call get_product and provide a valid SKU.

This function will check that the SKU exists in the inventory before applying the operation; if it does not, it will inform the user that the SKU does not exist. Adding the product already verifies that the input is otherwise valid.


change_bin(sku: int, bin: str, warehouse: WarehouseGraph)

This function changes the location of a product in the warehouse.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call change_bin and provide a valid SKU and bin location.


This function will check that the SKU exists in the inventory before applying the operation; if it does not, it will inform the user that the SKU does not exist. Adding the product already verifies that the input associated with the product is valid. The function additionally checks that the new bin exists in the warehouse.


find_bin(pos: str, sku: int, warehouse: WarehouseGraph)

This function will find the fastest path to a product's bin.

1. Create or use an InventoryTracker instance
2. Add one or more product SKUs using the add_product function.
3. Call find_bin and provide the starting position, a valid SKU, and the WarehouseGraph class


This function will check that the SKU exists in the inventory before applying the operation; if it does not, it will inform the user that the SKU does not exist. The call to find path through the WarehouseGraph will ensure that the new bin provided exists as well.


Class: OrderTracker

Functions:

add_order(products: dict)

This function adds an order object to the order queue and gives it an identifying number.

1. Create or use an OrderTracker instance
2. Call add_order and provide a valid Order

This function does a type check to ensure a valid order object is being passed as a parameter.


serve_order()

This function returns the next order in the queue for processing, prints its details, and removes it from the queue.

1. Create or use an OrderTracker instance
2. Call serve_order

This function checks to see if there are orders in the queue, if the queue is empty the program inform the users, otherwise it returns the most recent order.


view_order()

This function returns the most recent order in the queue.

1. Create or use an OrderTracker instance
2. Call view_order


requeue()

This function sends the most recent order to the back of the queue.

1. Create or use an OrderTracker instance
2. Call requeue

This function ensures that the queue is not empty before attempting to pop from it and re-append it to the queue.



Class: Order

Functions:


add_product(sku:int, inventory: dict, quantity, task_tracker: TaskTracker)

This function adds a product, and its quantity to the order object's products. If the product is already in the order, it updates the quantity instead.

1. Create or use an Order instance
2. Create or use a InventoryTracker instance
3. Create or use a TaskTracker instance
4. Call add_product function and provide sku, inventory, quantity, and TaskTracker arguments.

This function checks that a valid TaskTracker has been provided, the SKU exists, the quantity is an int, and that there is enough inventory to accommodate the order quantity. This prevents overextending inventory and invalid inputs.


remove_product(sku: int, inventory: dict, quantity: int)

This function reduces the quantity of a product by the quantity provided. If the quantity is 0 or more than the current order quantity, the product is removed from the order completely.

1. Create or use an Order instance
2. Create or use a InventoryTracker instance
3. Create or use a TaskTracker instance
4. Call add_product function and provide sku, inventory, quantity, and TaskTracker arguments.

This function checks that the sku is currently in the order and that the quantity supplied is an int. It covers inputs for all ranges including negative numbers.



cancel_order(inventory: dict)

This function cancels an order completely, and restores all stock levels for the selected orders.

1. Create or use an Order instance
2. Call cancel_order and provide an inventory dictionary

This function will only execute if there are products in the object and avoids empty queue issues. Since inventory dicts are guaranteed to have validated SKUs the stock levels will be adjusted accordingly.



Class: TaskTracker

Functions:


add_task(priority, task)

This functions adds a task along with its priority to a priority queue.

1. Create or use an TaskTracker instance
2. Call add_task and provide number for the priority and the task

This function checks that the priority is an int, and the task is a string, and notifies the user if they are not.


serve_task()


This function removes the task with the highest priority (front) of the queue and prints it for the user.

1. Create or use an Order instance
2. Call serve_task and provide an inventory dictionary

This function checks to ensure there are tasks in the queue before attempting to return one.


check_task()

This functions returns the task with the highest priority and prints it for the user.

1. Create or use an Order instance
2. Call check_task and provide an inventory dictionary

This function checks to ensure there are tasks in the queue before attempting to return one.


add_stock_alert(sku: int, inventory: dict, priority: int)

This function adds a restock alert to the priority task queue for an item associated with a SKU.

1. Create or use an Order instance
2. Call add_stock_alert and provide a valid SKU, inventory dictionary, and priority

This function ensures that the SKU is a valid product by checking for its existence in the InventoryTracker.



Class: WarehouseGraph

Functions:

find_path(start:str, end:str)

This function takes a starting position, and a destination, and returns the faster path between the two.


1. Create or use a WarehouseGraph instance
2. Call find_path and provide a valid starting position and destination


This function will confirm that the two positions provided as arguments exist in the warehouse. The type is already validated by the warehouse when
destinations are created.


add_destination(destination: str):

This function adds a new destination to the WarehouseGraph

1. Create or use a WarehouseGraph instance
2. Call add_destination and provide a valid destination

This function validates that the destination provide is a str in alignment with the graph's conventions.


add_path(start: str, end: str, weight: int)


This function creates a new path in the warehouse between two points, and sets the weight between them.

1. Create or use a WarehouseGraph instance
2. Call add_path and provide a valid starting position, destination, and weight

This function checks that the weight provided is an int and is greater than 0. The function also checks that both destinations exist in the warehouse graph. If these conditions aren't met the user is provided with the details. 



remove_edge(start: str, end: str)

This function removes an edge (path) between 2 destinations.

1. Create or use a WarehouseGraph instance
2. Call remove_edge and provide a valid start position and end destination


This function checks that both the start and end positions exist in the warehouse, which is pre-validated when initially added.


remove_node(node: str)

This function removes a destination (node) from the warehouse graph.

1. Create or use a WarehouseGraph instance
2. Call remove_node and provide a valid destination


This function checks that both the destination exist in the warehouse, which is pre-validated when initially added.


display_layout()

This function provides a layout of the warehouse and saves a visual layout of the warehouse to a file.

1. Create or use a WarehouseGraph instance
2. Call display_layout

This function does not take inputs and will create a visual representation of the warehouse's current graph.

