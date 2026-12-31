from Adventure_Vault.utilities.validators import Validator
from colorama import Fore

class Inventory(Validator):
    item_id = 1
    full_id = "I001"

    def add_item(self, item_name, item_type, quantity, value, hero_id):
        old_items = self.load_items()
        ids = [
            int(item["item_id"][1:])
            for item in old_items
        ]

        self.item_id = max(ids) + 1

        if Inventory.item_id < 10:
            Inventory.full_id = f"I00{Inventory.item_id}"
        elif Inventory.item_id >= 10 and Inventory.item_id < 100:
            Inventory.full_id = f"I0{Inventory.item_id}"
        else:
            Inventory.full_id = f"I{Inventory.item_id}"

        self.item_data = {
            "item_id" : Inventory.full_id, 
            "item_name" : item_name, 
            "item_type" : item_type, 
            "quantity" : quantity, 
            "value" : value, 
            "hero_id" : hero_id
        }

        Inventory.item_id += 1

        validate = self.check_items_input(self.item_data)

        if validate == -1:
            print(Fore.RED + "     Item ID already exists in the database")
        elif validate == -2:
            print(Fore.RED + "     Item type must be Consumable, Armor or Weapon")
        elif validate == -3:
            print(Fore.RED + "     Item always assigns with existing heroes")
        elif validate == -4:
            print(Fore.RED + "     Item quantity must be less than 100")
        elif validate == -5:
            print(Fore.RED + "     The hero ID of the item is not assigned")
        elif validate == 1:
            old_items.append(self.item_data)
            self.save_items(old_items)
            print(Fore.CYAN + f"     Item with ID : {self.item_data['item_id']} successfully added in the database.")

    def update_item_quantity(self, id, quantity):
        old_item = self.load_items()
        found = False

        for item in old_item:
            if int(item["item_id"][1:]) == id:
                found = True
                item["quantity"] = quantity

        if found:
            self.save_items(old_item)
            print(Fore.CYAN + "     The item of the quantity successfully updated, new quantity: {quantity}.")
        else:
            print(Fore.RED + "     ID does not exist in the database")

    def delete_item(self, id):
        items = self.load_items()
        found = False

        for item in items:
            if int(item["item_id"][1:]) == id:
                found = True
                items.remove(item)

        if found:
            self.save_items(items)
            print(Fore.RED + f"     The item with ID: {id} successfully deleted from the database")
        else:
            print(Fore.RED + f"     The item with ID: {id} does not exist in the database")
    
    def show_all_items(self):
        items = self.load_items()
        return items
