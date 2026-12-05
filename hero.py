# import random
#
# LOCATIONS = [
#     "Забуті катакомби Ешборну",
#     "Кришталева безодня",
#     "Кузня тіней",
# ]
#
# CLASSES = {
#     "Воїн": {"hp": 120, "attack": 18, "item": "Сталевий щит"},
#     "Маг": {"hp": 80, "attack": 26, "item": "Рунічний посох"},
#     "Слідопит": {"hp": 100, "attack": 22, "item": "Ельфійський лук"},
# }
#
#
# def create_hero(name, hero_class):
#     if hero_class not in CLASSES:
#         hero_class = "Воїн"  #клас за замовчуванням
#     base = CLASSES[hero_class]
#     return {
#         "name": name,
#         "class": hero_class,
#         "hp": base["hp"],
#         "attack": base["attack"],
#         "inventory": [base["item"], "Зілля лікування"],
#         "start_location": random.choice(LOCATIONS),
#     }
#
#
# def show_stats(hero):
#     print(f"\n--- {hero['name']} ({hero['class']}) ---")
#     print(f"HP: {hero['hp']} | Атака: {hero['attack']}")
#     print("Інвентар:", ", ".join(hero["inventory"]))
#     print("Стартова локація:", hero["start_location"])




class Hero:
    fraction = "Alliance of mankind"

    def __init__(self, name, hp=100,attack=20, defence=5, level=1):
        self.name = name
        self.hp = 0
        self.hp = hp
        self.attack = attack
        self.level = level
        self.defence = defence

    def __str__(self):
        return(f"Hero: {self.name} | Level: {self.level} | HP: {self.hp} | Attack: {self.attack} | Defence: {self.defence}")

char_1 = Hero("dimitri_dementia", 140, 10, 8, 1)
print(char_1)