import random
from base_character import Character

class Snake(Character):
    def __init__(self, name, hp, attack_power, poison_duration, poison_chance):
        super().__init__(name, hp, attack_power)
        self.poison_duration = poison_duration
        self.poison_chance = poison_chance

    def attack(self, target: Character):
        target.take_damage(self.attack_power)

        if random.random() < self.poison_chance:
            self.apply_poison(target)
            
    def apply_poison(self, target: Character):
        target.effects["poison"] = {'damage': int(self.attack_power / 4), "duration": self.poison_duration}
    
    def __str__(self):
        base_info = super().__str__()
        return f"Class: Snake, {base_info}, Poison Duration: {self.poison_duration}, Poison Chance: {self.poison_chance * 100}%"

class Ogre(Character):
    def __init__(self, name, hp, attack_power, stun_chance):
        super().__init__(name, hp, attack_power)
        self.stun_chance = stun_chance

    def attack(self, target: Character):
        target.take_damage(self.attack_power)
        
        if random.random() < self.stun_chance:
            self.apply_stun(target)

    def apply_stun(self, target):
        target.effects['stun'] = {'duration': 1}

    def __str__(self):
        base_info = super().__str__()
        return f"Class: Ogre, {base_info}, Stun Chance: {self.stun_chance * 100}%"