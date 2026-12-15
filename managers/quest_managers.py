from Adventure_Vault.utilities.validators import Validator
from datetime import datetime

class Quest(Validator):
    quest_id = 1
    def __init__(self, title, description, difficulty, reward_xp, reward_gold, assigned_hero, status="pending"):
        # self.title = title
        # self.description = description
        # self.difficulty = difficulty
        # self.reward_xp = reward_xp
        # self.reward_gold = reward_gold
        # self.assigned_hero = assigned_hero
        # self.status = status
        self.quest_data = {
            "quest_id" : self.quest_id,
            "title" : title,
            "description" : description,
            "difficulty" : difficulty,
            "reward_xp" : reward_xp,
            "reward_gold" : reward_gold,
            "assigned_hero" : assigned_hero,
            "status" : status,
            "created_at" : str(datetime.today()),
            "completed_at" : None
        }
        self.quest_id += 1

    def save_quest(self):
        old_quests = self.load_quests()
        old_quests.append(self.quest_data)
        self.save_quests(old_quests)

    def get_info(self):
        validate = self.check_quests_input(self.quest_data)

        if validate == -1:
            print("The title of the quest is empty.")
        elif validate == -2:
            print("The hero is not assigned in the quest.")
        elif validate == -3:
            print("The difficulty level of the quest must be from this [easy, medium, hard].")
        elif validate == -4:
            print("The ID of the quest is already exists in the database.")
        elif validate == -5:
            print("The quest always assigns with existing heroes.")
        else:
            self.save_quest()
            print(f"The quest with ID: {self.quest_id - 1} successfully saved in the database.")

    def complete_quest(self, id):
        quests = self.load_quests()
        heroes = self.load_heroes()
        found = False
        isPending = False

        xp, gold = 0, 0
        for quest in quests:
            if quest["quest_id"] == id:
                if quest["status"] == "pending":
                    xp, gold = quest["reward_xp"], quest["reward_gold"]
                    quest["status"] = "completed"
                    quest["completed_at"] = str(datetime.today())
                    for hero in heroes:
                        if quest["assigned_hero"] == hero["name"]:
                            hero["xp"] += xp
                            hero["gold"] += gold
                            hero["completed_quest_id"] = id
                            break
                    found = True
                    isPending = False

                else:
                    found = True
                    isPending = True
           

        if found and not isPending:
            self.save_heroes(heroes)
            self.save_quests(quests)
            print(f"Quest successfully completed at {datetime.today()}")
        elif isPending and found:
            print(f"The quest with ID: {id} is already completed.")
        else:
            print("ID not found")

title = "Dragon's Cave"
description = "Explore the dragon's cave."
difficulty = "hard"
reward_xp = 500
reward_gold = 250
assigned_hero = "lakha"
quest = Quest(title=title, description=description, difficulty=difficulty, reward_gold=reward_gold, reward_xp=reward_xp, assigned_hero=assigned_hero)
quest.complete_quest(1)

# python -m Adventure_Vault.managers.quest_managers