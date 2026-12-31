from Adventure_Vault.utilities.file_handler import DatabaseControl

class SearchHeroes(DatabaseControl):
    def search_hero_id(self, id):
        heroes = self.load_heroes()
        left = 0
        right = len(heroes) - 1
        founded_hero = []
        
        while left <= right:
            middle = (left + right) // 2
            hero_id = int(heroes[middle]["hero_id"][1:])
            if hero_id == id:
                founded_hero.append(heroes[middle])
                return founded_hero
            elif id > hero_id:
                left = middle + 1
            else:
                right = middle - 1

        return -1

    def hero_name(self, name):
        heroes = self.load_heroes()
        founded_hero = []
        hero = [
            hero
            for hero in heroes
            if hero["name"] == name
        ]

        if hero:
            founded_hero.append(hero[0])
            return founded_hero
        else:
            return -1

    def all_hero_classes(self, hero_class):
        heroes = self.load_heroes()

        hero = [
            hero
            for hero in heroes
            if hero["hero_class"] == hero_class
        ]

        if hero:
            return hero
        else:
            return -1
        
    def all_hero_level(self, level):
        heroes = self.load_heroes()

        hero = [
            hero
            for hero in heroes
            if hero["level"] == level
        ]

        if hero:
            return hero
        else:
            return -1
        
    def highest_xp_hero(self):
        heroes = self.load_heroes()
        xp = [
            hero["xp"]
            for hero in heroes
        ]

        max_xp = max(xp)

        hero = [
            hero
            for hero in heroes
            if hero["xp"] == max_xp
        ]

        return hero
    
    def search_item_name(self, name):
        items = self.load_items()

        item = [
            item
            for item in items
            if item["item_name"] == name
        ]

        if item:
            return item
        else:
            return -1

class SearchQuests(DatabaseControl):
    def search_quest_id(self, id):
        quests = self.load_quests()
        left = 0
        right = len(quests) - 1

        founded_quest = []

        while left <= right:
            middle = (left + right) // 2
            quest_id = int(quests[middle]["quest_id"][1:])

            if quest_id == id:
                founded_quest.append(quests[middle])
                return founded_quest
            elif id > quest_id:
                left += 1
            else:
                right = middle - 1

        return -1
            
    def search_quest_title(self, title):
        quests = self.load_quests()

        quest = [
            quest
            for quest in quests
            if quest["title"] == title
        ]

        if quest:
            return quest
        else:
            return -1

    def search_quest_status(self, status):
        quests = self.load_quests()

        quest = [
            quest
            for quest in quests
            if quest["status"] == status
        ]

        if quest:
            return quest
        else:
            return -1
