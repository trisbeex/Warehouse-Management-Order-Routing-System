import networkx as nx
import matplotlib.pyplot as plt

class WarehouseGraph():

    def __init__(self):
        self.warehouse = nx.Graph()
        self.warehouse.add_nodes_from(['Receiving', 'A1', 'A2', 'A3', 'B1', 'B2', 'B3'])
        self.warehouse.add_weighted_edges_from([
            ('Receiving', 'A1', 2),
            ('A1', 'A2', 1),
            ('A1', 'A3', 1),
            ('A1', 'B1', 2),
            ('B1', 'B2', 1),
            ('B1', 'B3', 1)])

    def find_path(self, start, end):
        if start in self.warehouse and end in self.warehouse:
            print(nx.shortest_path(self.warehouse, source=start, target=end, weight='weight'))
        else:
            print("Invalid Path. Start and End must exist in the Warehouse! Use add_destination to add nodes.")

    def add_destination(self, destination):
        if not isinstance(destination, str):
            print(f"Destination must be a str! Provided {type(destination).__name__}!")
        else:
            self.warehouse.add_node(destination)

    def add_path(self, start, end, weight):
        if not isinstance(weight, int) or weight < 1:
            print(f"Weight must be a number greater than 0 only! Provided {type(weight).__name__}!")
        elif start not in self.warehouse or end not in self.warehouse:
            print("Invalid Path. Start and End must exist in the Warehouse! Use add_destination to add nodes.")
        else: self.warehouse.add_weighted_edges_from([(start, end, weight)])

    def remove_edge(self, start, end):
        if start in self.warehouse and end in self.warehouse:
            self.warehouse.remove_edge(start, end)
        else:
            print("Invalid Path. Start and End must exist in the Warehouse!")

    def remove_node(self, node):
        if node in self.warehouse:
            self.warehouse.remove_node(node)
        else:
            print("Invalid Destination. Destination must exist in the Warehouse!")

    def display_layout(self):
        print(f"Destinations: {self.warehouse.nodes}")
        print(f"Routes: {self.warehouse.edges}")
        destinations = nx.spring_layout(self.warehouse)
        nx.draw(
            self.warehouse, destinations, with_labels=True,
            node_size=2500, node_color="pink",
            font_size=13, font_weight="bold"
        )
        nx.draw_networkx_edge_labels(
            self.warehouse, destinations,
            edge_labels=nx.get_edge_attributes(self.warehouse, "weight")
        )

        plt.savefig("warehouse.png")
