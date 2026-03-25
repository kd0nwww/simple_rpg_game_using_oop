from items import Item

class Character():
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.effects = {}
        self.equipment = {
            'weapon': None,
            'armor': None
        }
        self.inventory = []

    def attack(self, target: "Character"):
        if target.is_alive():
            target.take_damage(self.attack_power)

    def is_alive(self):
        return self.hp > 0
    
    def take_damage(self, amount):
        if self.hp < amount:
            self.hp = 0
        else:
            self.hp -= amount

    def is_stunned(self):
        return self.effects.get("stun", 0) > 0
    

    # Inventory
    def add_to_inventory(self, item: Item):
        self.inventory.append(item)

    def remove_from_inventory(self, item: Item):
        if item in self.inventory:
            self.inventory.remove(item)

    def display_inventory(self):
        if not self.inventory:
            print("Inventory is empty!")
        else:
            for item in self.inventory:
                print(item)

    # String representation
    def __str__(self):
        return f"Name: {self.name}, HP: {self.hp}, Attack: {self.attack_power}"