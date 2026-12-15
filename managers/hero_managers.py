from Adventure_Vault.utilities.file_handler import DatabaseControl
from Adventure_Vault.utilities.validators import Validator

# hero_id = 0
class Hero(Validator):
    hero_id = 0
    def __init__(self, name, hero_class, age, attack=100, defense=200, level=1, xp=0, health=100, gold=100):
        # self.hero_id = Hero.hero_id
        # self.name = name
        # self.hero_class = hero_class
        # self.age = age
        # self.health = health
        # self.attack = attack
        # self.defense = defense
        # self.level = level
        # self.xp = xp 
        # self.gold = gold
        self.hero_data = {
            "hero_id" : self.hero_id,
            "name" : name,
            "hero_class" : hero_class,
            "age" : age,
            "health" : health,
            "attack" : attack,
            "defense" : defense,
            "level" : level,
            "xp" : xp,
            "gold" : gold,
            "completed_quest_id" : None
        }
        self.hero_id += 1
    def save_hero(self):
        old_data = self.load_heroes()
        old_data.append(self.hero_data)
        self.save_heroes(old_data)

    def get_info(self):
        validate = self.check_hero_inputs(self.hero_data)
        if validate == -1:
            print("Hero name must not be empty.")
        elif validate == -2:
            print(f"The hero with ID: {self.hero_id - 1} already exists in the database.") 
        elif validate == -3:
            print(f"You choosed hero class: {self.hero_class} please choose one from this [Warrior, Mage, Archer]")
        else:
            self.save_hero()
            print(f"The hero {self.hero_data['name']} is created successfully.")

    def delete_hero(self, id):
        old_data = self.load_heroes()
        deleted = False
        quests = self.load_quests()
        for hero in old_data:
            if hero["hero_id"] == id:
                if hero["completed_quest_id"] != None:
                    for quest in quests:
                        if hero["completed_quest_id"] == quest["quest_id"]:
                            quest["status"] = "pending"
                            quest["completed_at"] = None
                            self.save_quests(quests)
                            break     

                old_data.remove(hero)
                self.save_heroes(old_data)
                deleted = True
                
        if deleted:
            print(f"The hero with ID: {id} successfully deleted from the database.")
        else:
            print(f"ID does not exists in the database.")

name = "lakha"
age = 90
hero_class = "warrior"
hero = Hero(name=name, hero_class=hero_class, age=age)
hero.delete_hero(0)

# name = "pratik"
# age = 30
# hero_class = "archer"
# hero2 = Hero(name=name, hero_class=hero_class, age=age)
# hero2.get_info()

# python -m Adventure_Vault.managers.hero_managers