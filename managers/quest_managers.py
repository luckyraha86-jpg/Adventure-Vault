from Adventure_Vault.utilities.validators import Validator
from datetime import datetime
from colorama import Fore

class Quest(Validator):
    quest_id = 1
    full_id = "Q001"

    def add_quest(self, title, description, difficulty, reward_xp, reward_gold, assigned_hero, status="pending"):
        old_quests = self.load_quests()
        ids = [
                int(quest["quest_id"][1:])
                for quest in old_quests
        ]

        Quest.quest_id = max(ids) + 1

        if Quest.quest_id < 10:
            Quest.full_id = f"Q00{Quest.quest_id}"
        elif Quest.quest_id >= 10 and Quest.quest_id < 100:
            Quest.full_id = f"Q0{Quest.quest_id}"
        else:
            Quest.full_id = f"Q{Quest.quest_id}"

        self.quest_data = {
            "quest_id" : Quest.full_id,
            "title" : title,
            "description" : description,
            "difficulty" : difficulty,
            "reward_xp" : reward_xp,
            "reward_gold" : reward_gold,
            "assigned_hero" : assigned_hero,
            "status" : status,
            "created_at" : str(datetime.strftime(datetime.today(), "%Y-%m-%d")),
            "completed_at" : "N/A"
        }

        Quest.quest_id += 1
        
        validate = self.check_quests_input(self.quest_data)

        if validate == -1:
            print(Fore.RED + "     The title of the quest is empty.")
        elif validate == -2:
            print(Fore.RED + "     The hero ID is not assigned in the quest.")
        elif validate == -3:
            print(Fore.RED + "     The difficulty level of the quest must be from this [easy, medium, hard].")
        elif validate == -4:
            print(Fore.RED + "     The ID of the quest is already exists in the database.")
        elif validate == -5:
            print(Fore.RED + "     The quest always assigns with existing heroes.")
        elif validate == -6:
            print(Fore.RED + "     The reward xp or reward gold must not be negative")
        else:    
            old_quests.append(self.quest_data)
            self.save_quests(old_quests)
            print(Fore.CYAN + f"     The quest with ID: {self.full_id} successfully saved in the database.")

    def complete_quest(self, id):
        quests = self.load_quests()
        heroes = self.load_heroes()
        items = self.load_items()

        found = False
        isPending = False
        death = False
        has_inventory = False

        xp, gold = 0, 0
        for quest in quests:
            if int(quest["quest_id"][1:]) == id:
                if quest["status"] == "pending":
                    xp, gold = quest["reward_xp"], quest["reward_gold"]
                    for hero in heroes:
                        for item in items:
                            if quest["assigned_hero"] == hero["name"] and item["hero_id"] == hero["hero_id"]:
                                has_inventory = True
                                if quest["difficulty"] == "hard" and hero["health"] > 0:
                                    hero["health"] -= 50
                                elif quest["difficulty"] == "medium" and hero["health"] > 0:
                                    hero["health"] -= 30
                                elif quest["difficulty"] == "easy" and hero["health"] > 0:
                                    hero["health"] -= 15

                                if hero["health"] <= 0:
                                    death = True

                                if not death:
                                    item["quantity"] -= 1
                                    hero["xp"] += xp
                                    hero["gold"] += gold
                                    hero["completed_quest_id"] = id 
                                    quest["status"] = "completed"
                                    quest["completed_at"] = str(datetime.strftime(datetime.today(), "%d/%m/%Y"))
                                break

                    self.save_heroes(heroes)

                    found = True
                    isPending = False

                else:
                    found = True
                    isPending = True
           

        if found and not isPending:
            if not death and has_inventory:
                self.save_quests(quests)
                self.save_items(items)
                date = datetime.strftime(datetime.today(), "%Y-%m-%d")
                print(Fore.CYAN + f"     Quest successfully completed at {date}")
            elif not has_inventory:
                print(Fore.RED + "      Hero does not has any inventory to do the quest")
            else:
                print(Fore.RED + "      Hero can't complete the quest and hero is dead because of lower HP")

        elif isPending and found:
            print(Fore.RED + f"     The quest with ID: {id} is already completed.")
        else:
            print(Fore.RED + "      ID not found")

    def delete_quest(self, id):
        quests = self.load_quests()
        found = False
        for quest in quests:
            if quest["quest_id"] == id:
                found = True
                quests.remove(quest)

        if found:
            self.save_quests(quests)
            print(Fore.RED + f"     The quest with ID: {id} successfully deleted from the database")
        else:
            print(Fore.RED + f"     The quest with ID: {id} does not exist in the database")

    def show_all_quests(self):
        quests = self.load_quests()
        return quests
