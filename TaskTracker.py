import heapq

class TaskTracker:
    def __init__(self):
        self.priority_queue = []
        heapq.heapify(self.priority_queue)

    def add_task(self, priority, task):
        if not isinstance(priority, int) :
            print(f'Priority must be a number only! Provided {type(priority).__name__}!')
        if not isinstance(task, str):
            print(f'Task must be a str only! Provided {type(task).__name__}!')
        else:
            heapq.heappush(self.priority_queue, (priority, task))


    def serve_task(self):
        if self.priority_queue:
            priority, task = heapq.heappop(self.priority_queue)
            print(f'Priority: {priority} {task}')
        else:
            print('No tasks in queue! Use the add_task method to add a task.')

    def check_task(self):
        if self.priority_queue:
            priority, task = self.priority_queue[0]
            print(f'Priority: {priority} {task}')
        else:
            print('No tasks in queue! Use the add_task method to add a task.')

    def add_stock_alert(self, sku, inventory, priority = 2):
        if sku in inventory:
            task = f'Stock Alert: {inventory[sku].name} {sku}'
            self.add_task(priority, task)
        else:
            print('SKU not found! Check the SKU or add the product to the Inventory Tracker.')
