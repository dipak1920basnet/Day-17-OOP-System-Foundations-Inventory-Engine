class Item:
    def __init__(self, name, price, quantity):
        self.name = name 
        self.price = price
        self.quantity = quantity

    def update_quantity(self, amount):
        self.quantity += amount
    
    def get_value(self):
        return self.price * self.quantity
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self,value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    @property 
    def quantity(self):
        return self._quantity
    
    @quantity.setter
    def quantity(self,value):
        if value < 0:
            raise ValueError("Quantity cannot be in negative")
        self._quantity = value

class Inventory:
    def __init__(self):
        self.items = {}

    def find_item(self,name):

        if name not in self.items:
            return False
        else:
            return True

    def add_items(self, item):
        items = item.name
        # prevent the duplicate addition
        available = self.find_item(items)
        if not available:
            self.items[items] = item
        else:
            self.items[items].quantity += item.quantity 

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]

    def get_total_value(self):
        total = 0

        for item in self.items.values():
            total += item.get_value()
        return total
    
    def list_items(self):
        for item in self.items:
            items = self.items[item.name]
            print(items.name, items.quantity, items.price)

    def low_stock_items(self):
        # low items list
        item_list = []
        for item in self.items:
            if item.quantity < 5:
                item_list.append(item.name)
        return item_list
    

item1 = Item("Pen", 10, 5)
item2 = Item("Pen", 10, 3)

inventory = Inventory()
inventory.add_items(item1)
inventory.add_items(item2)

print(inventory.get_total_value())
# print(inventory.list_items())