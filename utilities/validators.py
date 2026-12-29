from .file_handler import DatabaseControl

class Validator(DatabaseControl):
    def check_hero_inputs(self, hero_data):
        old_data = self.load_heroes()
        check = [
            False
            for hero in old_data
            if hero_data["hero_id"] == hero["hero_id"]
        ]
        if hero_data["name"] == "":
            return -1
        elif False in check:
            return -2
        elif hero_data["hero_class"] not in ["warrior", "mage", "archer"]:
            return -3
        else:
            return 1

    def check_quests_input(self, quest_data):
        old_quest = self.load_quests()
        hero_data = self.load_heroes()
        check1 = [
            False 
            for quest in old_quest
            if quest_data["quest_id"] == quest["quest_id"]
        ]

        check2 = [
            True
            for hero in hero_data
            if quest_data["assigned_hero"] == hero["name"]
        ]

        if quest_data["title"] == "":
            return -1
        elif quest_data["assigned_hero"] == "":
            return -2
        elif quest_data["difficulty"] not in ["easy", "medium", "hard"]:
            return -3
        elif False in check1:
            return -4
        elif True not in check2:
            return -5
        else:
            return 1

    def check_items_input(self, item_data):
        old_items = self.load_items()
        heroes = self.load_heroes()

        check1 = [
            True
            for item in old_items
            if int(item["item_id"][1:]) == int(item_data["item_id"][1:])
        ]

        check2 = [
            True
            for hero in heroes
            if int(hero["hero_id"][1:]) == item_data["hero_id"]
        ]

        if check1:
            return -1 
        elif item_data["item_type"] not in ["weapon", "armor", "consumable"]:
            return -2
        elif not check2:
            return -3
        elif item_data["quantity"] > 100:
            return -4
        elif item_data["hero_id"] == "":
            return -5
        else:
            return 1
# https://github.com/luckyraha86-jpg/Adventure-Vault.git