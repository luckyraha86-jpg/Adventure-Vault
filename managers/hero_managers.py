from Adventure_Vault.utilities.validators import Validator
from colorama import Fore

class Hero(Validator):
    hero_id = 1
    full_id = "H001"

    def add_hero(self, name, hero_class, age, attack=100, defense=200, level=1, xp=0, health=100, gold=100):
        old_data = self.load_heroes()
        ids = [
            int(hero["hero_id"][1:])
            for hero in old_data
        ]

        Hero.hero_id = max(ids) + 1

        if Hero.hero_id < 10:
            Hero.full_id = f"H00{Hero.hero_id}"
        elif Hero.hero_id >= 10 and Hero.hero_id < 100:
            Hero.full_id = f"H0{Hero.hero_id}"
        else:
            Hero.full_id = f"H{Hero.hero_id}"

        hero_data = {
            "hero_id" : Hero.full_id,
            "name" : name,
            "hero_class" : hero_class,
            "age" : age,
            "health" : health,
            "attack" : attack,
            "defense" : defense,
            "level" : level,
            "xp" : xp,
            "gold" : gold,
            "completed_quest_id" : "N/A"
        }

        Hero.hero_id += 1
        
        validate = self.check_hero_inputs(hero_data)

        if validate == -1:
            print(Fore.RED + "     Hero name must not be empty.")
        elif validate == -2:
            print(Fore.RED + f"    The Hero with ID: {self.full_id} already exists in the database.") 
        elif validate == -3:
            print(Fore.RED + f"    You choosed Hero class: {hero_class} please choose one from this (Warrior, Mage, Archer)")
        elif validate == -4:
            print(Fore.RED + "    Hero age must not be equal or less than 5")
        else:
            old_data.append(hero_data)
            self.save_heroes(old_data)
            print(Fore.CYAN + f"     The Hero {hero_data['name']} is created successfully.")

    def delete_hero(self, id):
        old_data = self.load_heroes()
        deleted = False
        quests = self.load_quests()
        for hero in old_data:
            if hero["hero_id"] == id:
                if hero["completed_quest_id"] != "N/A":
                    for quest in quests:
                        if hero["completed_quest_id"] == int(quest["quest_id"][1:]):
                            quests.remove[quest]
                            self.save_quests(quests)
                            break     

                old_data.remove(hero)
                self.save_heroes(old_data)
                deleted = True
                
        if deleted:
            print(Fore.CYAN + f"     The hero with ID: {id} successfully deleted from the database.")
        else:
            print(Fore.RED + f"     ID does not exists in the database.")

    def show_all_heroes(self):
        heroes = self.load_heroes()
        return heroes
