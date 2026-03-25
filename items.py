from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from base_character import Character

class Item(ABC):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Name: {self.name}"

class ConsumableItem(Item):
    def __init__(self, name, quantity):
        super().__init__(name)
        self.quantity = quantity

    def use(self, target: Character):
        if self.quantity > 0:
            self.apply_effect(target)
            self.quantity -= 1

            if self.quantity <= 0:
                target.remove_from_inventory(self)

    @abstractmethod
    def apply_effect(self, target: Character):
        pass

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info}, Quantity: {self.quantity}"

class HealingPotion(ConsumableItem):
    def __init__(self, name, quantity, hp_to_heal):
        super().__init__(name, quantity)
        self.hp_to_heal = hp_to_heal

    def apply_effect(self, target: Character):
        target.hp += self.hp_to_heal

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info}, Heals: {self.hp_to_heal} HP"


class Antidote(ConsumableItem):
    def __init__(self, name, quantity):
        super().__init__(name, quantity)

    def apply_effect(self, target: Character):
        if 'poison' in target.effects:
            target.effects.pop("poison")

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info}"

class EquippableItem(Item):
    def __init__(self, name, slot, attack_bonus=0):
        super().__init__(name)
        self.slot = slot
        self.attack_bonus = attack_bonus

    def apply_bonuses(self, target: Character):
        target.attack_power += self.attack_bonus

    def remove_bonuses(self, target: Character):
        target.attack_power -= self.attack_bonus

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info}, Slot: {self.slot}, Attack Bonus: {self.attack_bonus}"

class Weapon(EquippableItem):
    def __init__(self, name, attack_bonus, weapon_type="sword"):
        super().__init__(name, slot="weapon", attack_bonus=attack_bonus)
        self.weapon_type = weapon_type

    def __str__(self):
        return f"{super().__str__()}, Type: {self.weapon_type}"