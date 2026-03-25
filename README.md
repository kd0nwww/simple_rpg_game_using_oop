# Fantasy Heroes - Мини-система фэнтези-боя

Учебный проект на Python 3 для демонстрации принципов ООП: наследование, инкапсуляция, полиморфизм.

## Структура проекта

| Файл | Описание |
|------|----------|
| `base_character.py` | Базовый класс `Character` |
| `heroes.py` | Классы героев |
| `monsters.py` | Классы монстров |
| `items.py` | Предметы и инвентарь |

## Реализованные классы

### Базовый класс Character
- Атрибуты: `name`, `hp`, `attack_power`, `effects`, `equipment`, `inventory`
- Методы: `attack()`, `take_damage()`, `is_alive()`, `is_stunned()`
- Управление инвентарём: `add_to_inventory()`, `remove_from_inventory()`, `display_inventory()`

### Герои (наследники Character)

| Класс | Особенность |
|-------|-------------|
| **Mage** | Использует ману. При 50+ маны наносит двойной урон |
| **Knight** | Имеет броню, снижающую входящий урон |
| **Assassin** | Каждая 3-я атака наносит критический урон (x2) |

### Монстры (наследники Character)

| Класс | Особенность |
|-------|-------------|
| **Snake** | Шанс отравить цель (урон по времени) |
| **Ogre** | Шанс оглушить цель на 1 ход |

### Предметы

| Класс | Тип | Описание |
|-------|-----|----------|
| **HealingPotion** | Расходуемый | Восстанавливает HP |
| **Antidote** | Расходуемый | Снимает эффект яда |
| **Weapon** | Экипируемый | Увеличивает силу атаки |

## Запуск

```bash
python main.py
```

## Пример использования

```python
from heroes import Mage, Knight
from monsters import Snake
from items import HealingPotion

# Создание персонажей
mage = Mage("Gandalf", hp=100, attack_power=25, mana=100)
knight = Knight("Arthur", hp=150, attack_power=20, armor=10)
snake = Snake("Viper", hp=50, attack_power=15, poison_duration=3, poison_chance=0.5)

# Добавление предмета в инвентарь
potion = HealingPotion("Health Potion", quantity=2, hp_to_heal=30)
knight.add_to_inventory(potion)

# Бой
mage.attack(snake)      # Маг атакует змею (двойной урон при наличии маны)
snake.attack(knight)    # Змея атакует рыцаря (шанс отравления)
potion.use(knight)      # Рыцарь использует зелье лечения

print(mage)    # Class: Mage, Name: Gandalf, HP: 100, Attack: 25, Mana: 50
print(knight)  # Class: Knight, Name: Arthur, HP: 145, Attack: 20, Armor: 10
```

## Требования

- Python 3.x
- Без сторонних библиотек
