import json
import os

FILENAME1 = "Adventure_Vault/data/heroes.json"
FILENAME2 = "Adventure_Vault/data/quests.json"
FILENAME3 = "Adventure_Vault/data/inventory.json"

class DatabaseControl():
    def load_heroes(self):
        try:
            if os.path.exists(FILENAME1):
                with open(FILENAME1, "r")as f:
                    data = json.load(f)
                    return data
                
            return []

        except json.JSONDecodeError:
            return []

    def save_heroes(self, hero):
        with open(FILENAME1, "w")as f:
            json.dump(hero, f, indent=4)

    def load_quests(self):
        try:
            if os.path.exists(FILENAME2):
                with open(FILENAME2, "r")as f:
                    data = json.load(f) 
                    return data
            return []

        except json.JSONDecodeError:
            return []

    def save_quests(self, data):
        with open(FILENAME2, "w")as f:
            json.dump(data, f, indent=4)
            
    def load_items(self):
        try:
            if os.path.exists(FILENAME3):
                with open(FILENAME3, "r")as f:
                    data = json.load(f)
                    return data

        except json.JSONDecodeError:
            return []

    def save_items(self, data):
        with open(FILENAME3, "w")as f:
            json.dump(data, f, indent=4)
