from Adventure_Vault.utilities.file_handler import DatabaseControl
from datetime import datetime, date, timedelta

class SortHeroes(DatabaseControl):
    def sort_hero_xp(self):
        heroes = self.load_heroes()

        for i in range(len(heroes)):
            for j in range(0, len(heroes) - i - 1):
                if heroes[j]["xp"] < heroes[j+1]["xp"]:
                    heroes[j], heroes[j+1] = heroes[j+1], heroes[j]

        return heroes

    def sort_hero_gold(self):
        heroes = self.load_heroes()

        for i in range(len(heroes)):
            for j in range(0, len(heroes) - i - 1):
                if heroes[j]["gold"] < heroes[j+1]["gold"]:
                    heroes[j], heroes[j+1]

        return heroes

    def sort_hero_level(self):
        heroes = self.load_heroes()

        for i in range(len(heroes)):
            f = i
            for j in range(i+1, len(heroes)):
                if heroes[f]["level"] < heroes[j]["level"]:
                    f = j

            if f != i:
                heroes[i], heroes[f] = heroes[f], heroes[i]

        return heroes

    def sort_hero_health(self):
        heroes = self.load_heroes()

        for i in range(len(heroes)):
            f = i
            for j in range(i+1, len(heroes)):
                if heroes[f]["health"] < heroes[j]["health"]:
                    f = j

            if f != i:
                heroes[i], heroes[f] = heroes[f], heroes[i]

        return heroes

    def sort_hero_attack(self):
        heroes = self.load_heroes()

        for i in range(1, len(heroes)):
            key = heroes[i]
            j = i - 1
            while j >= 0 and heroes[j]["attack"] < key["attack"]:
                heroes[j + 1] = heroes[j]
                j -= 1

            heroes[j + 1] = key

        return heroes

    def sort_hero_defense(self):
        heroes = self.load_heroes()

        for i in range(1, len(heroes)):
            key = heroes[i]
            j = i - 1
            while j >= 0 and heroes[j]["defense"] < key["defense"]:
                heroes[j + 1] = heroes[j]
                j -= 1

            heroes[j + 1] = key

        return heroes

    def sort_hero_names(self):
        heroes = self.load_heroes()
        return sorted(heroes, key=lambda x: x["name"])

    def sort_inventory_quantities(self):
        items = self.load_items()

        for i in range(len(items)):
            f = i
            for j in range(i, len(items)):
                if items[f]["quantity"] < items[j]["quantity"]:
                    f = j

            if f != i:
                items[i], items[f] = items[f], items[i]

        return items

class SortQuests(DatabaseControl):
    def sort_quest_difficulties(self):
            quests = self.load_quests()

            difficulty_order = {
                "easy": 1,
                "medium": 2,
                "hard": 3
            }
            
            for i in range(len(quests)):
                for j in range(0, i):
                    if difficulty_order[quests[j]["difficulty"]] > difficulty_order[quests[j+1]["difficulty"]]:
                        quests[j], quests[j+1] = quests[j+1], quests[j]
    
            return quests
    
    def sort_quest_reward_xp(self):
        quests = self.load_quests()

        for i in range(1, len(quests)):
            key = quests[i]
            j = i-1
            while j >= 0 and quests[j]["reward_xp"] < key["reward_xp"]:
                quests[j + 1] = quests[j]
                j -= 1

            quests[j + 1] = key

        return quests
    
    def sort_quest_completion_date(self):
        quests = self.load_quests()
    
        for i in range(1, len(quests)):
            key = quests[i]
            j = i-1
            if quests[j]["completed_at"] != "N/A" and key["completed_at"] != "N/A":
                diff = (datetime.strptime(quests[j]["completed_at"], "%Y-%m-%d") - datetime.strptime(key["completed_at"], "%Y-%m-%d")).days
                while j >= 0 and diff <= -1:
                    quests[j + 1] = quests[j]
                    j -= 1
                    diff = (datetime.strptime(quests[j]["completed_at"], "%Y-%m-%d") - datetime.strptime(key["completed_at"], "%Y-%m-%d")).days
                    print(diff)

                quests[j + 1] = key

        return quests
