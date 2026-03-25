from base_character import Character
        
class Mage(Character):
    def __init__(self, name, hp, attack_power, mana): 
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def attack(self, target: Character):
        if target.is_alive():
            if self.mana >= 50:
                target.take_damage(2 * self.attack_power)
                self.mana -= 50
            else: 
                target.take_damage(self.attack_power)

    def __str__(self):
        base_info = super().__str__()
        return f"Class: Mage, {base_info}, Mana: {self.mana}"

class Knight(Character):
    def __init__(self, name, hp, attack_power, armor):
        super().__init__(name, hp, attack_power)
        self.armor = armor

    def take_damage(self, amount):
        if self.hp + self.armor < amount:
            self.hp = 0
        else:
            self.hp = self.hp - amount + self.armor

    def __str__(self):
        base_info = super().__str__()
        return f"Class: Knight, {base_info}, Armor: {self.armor}"

class Assassin(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)
        self.attack_counter = 0

    def attack(self, target):
        self.attack_counter += 1
        damage = self.attack_power
        
        if self.attack_counter % 3 == 0:
            damage *= 2
        
        target.take_damage(damage)

    def __str__(self):
        base_info = super().__str__()
        return f"Class: Assassin, {base_info}"