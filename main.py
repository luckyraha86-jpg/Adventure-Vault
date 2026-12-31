import os
from colorama import Fore, Style, init
from Adventure_Vault.managers.hero_managers import Hero
from Adventure_Vault.managers.quest_managers import Quest
from Adventure_Vault.managers.inventory_manager import Inventory
from Adventure_Vault.algorithms.sorting import SortHeroes, SortQuests
from Adventure_Vault.algorithms.searching import SearchHeroes, SearchQuests
from Adventure_Vault.utilities.statistics import Statistics
import pandas as pd
from tabulate import tabulate

init(autoreset=True)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def show_banner():
    print(Fore.CYAN + Style.BRIGHT + "  " + "═" * 68)
    print(Fore.MAGENTA + Style.BRIGHT + r"""
   █████╗ ██████╗ ██╗   ██╗███████╗███╗   ██╗████████╗██╗   ██╗██████╗ ███████╗
  ██╔══██╗██╔══██╗██║   ██║██╔════╝████╗  ██║╚══██╔══╝██║   ██║██╔══██╗██╔════╝
  ███████║██║  ██║██║   ██║█████╗  ██╔██╗ ██║   ██║   ██║   ██║██████╔╝█████╗  
  ██╔══██║██║  ██║╚██╗ ██╔╝██╔══╝  ██║╚██╗██║   ██║   ██║   ██║██╔══██╗██╔══╝  
  ██║  ██║██████╔╝ ╚████╔╝ ███████╗██║ ╚████║   ██║   ╚██████╔╝██║  ██║███████╗
  ╚═╝  ╚═╝╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═══╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚══════╝""")
    print(Fore.CYAN + Style.BRIGHT + r"""
                    ██╗   ██╗ █████╗ ██╗   ██╗██╗  ████████╗
                    ██║   ██║██╔══██╗██║   ██║██║  ╚══██╔══╝
                    ██║   ██║███████║██║   ██║██║     ██║   
                    ╚██╗ ██╔╝██╔══██║██║   ██║██║     ██║   
                     ╚████╔╝ ██║  ██║╚██████╔╝███████╗██║   
                      ╚═══╝  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝   
""")
    print(Fore.CYAN + Style.BRIGHT + "  " + "═" * 68)
    print(Fore.YELLOW + Style.BRIGHT + "                    ⚔  YOUR RPG COMMAND CENTER  ⚔")
    print(Fore.CYAN + Style.BRIGHT + "  " + "═" * 68 + "\n")


def show_menu():
    print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
    print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "             MAIN MENU              " + Fore.WHITE + "│")
    print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
    print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.WHITE + "  Heroes                       │")
    print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.WHITE + "  Quests                       │")
    print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.WHITE + "  Inventory                    │")
    print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.WHITE + "  Statistics                   │")
    print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.RED + "[5]" + Fore.WHITE + "  Exit                         │")
    print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")


def main():
    while True:
        clear()
        show_banner()
        show_menu()
        hero = Hero()
        sort_heroes = SortHeroes()
        search_heroes = SearchHeroes()

        quest = Quest()
        sort_quests = SortQuests()
        search_quests = SearchQuests()

        inventory = Inventory()
        statistics = Statistics()

        choice = input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-5): " + Fore.WHITE).strip()

        if choice == "1":
            print(Fore.CYAN + "\n   [Opening Heroes Panel...]")
            print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
            print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "           HEROES MANAGER           " + Fore.WHITE + "│")
            print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.WHITE + "  Add Hero                     │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.WHITE + "  Delete Hero                  │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.WHITE + "  Show All Heroes              │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.WHITE + "  Sorting                      │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[5]" + Fore.WHITE + "  Searching                    │")     
            print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

            try:
                choice1 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-3): " + Fore.WHITE))
            except ValueError:
                print(Fore.RED + "  It must be integer")
                continue
                
            if choice1 == 1:
                hero_name = input(Fore.YELLOW + "     Enter the Hero name: ")
                try:
                    age = int(input(Fore.YELLOW + "     Enter the age of Hero: "))
                except ValueError:
                    print(Fore.RED + "     Age must be integer!")
                    continue

                hero_class = input(Fore.YELLOW + "     Select a Hero class (Warrior, Mage, Archer): ").strip().lower()
                hero.add_hero(name=hero_name, age=age, hero_class=hero_class)
            
            elif choice1 == 2:
                hero_id = input(Fore.YELLOW + "     Enter the ID of the Hero that you want to delete: ")
                hero.delete_hero(hero_id)

            elif choice1 == 3:
                all_heroes = hero.show_all_heroes()
                if all_heroes:
                    df = pd.DataFrame(all_heroes)
                    print(Fore.YELLOW + tabulate(df, headers="keys"))
                else:
                    print(Fore.RED + "     No Hero is added in the database yet")

            elif choice1 == 4:
                print(Fore.CYAN + "\n   [Opening Sorting Panel...]")
                print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
                print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "              SORTING              " + Fore.WHITE + " │")
                print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.MAGENTA + "  Sort By XP                  ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.MAGENTA + "  Sort By Gold                ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.MAGENTA + "  Sort By Level               ",Fore.WHITE + Style.BRIGHT +"│")     
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.MAGENTA + "  Sort By Health              ",Fore.WHITE + Style.BRIGHT +"│")     
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[5]" + Fore.MAGENTA + "  Sort By Attack              ",Fore.WHITE + Style.BRIGHT +"│")     
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[6]" + Fore.MAGENTA + "  Sort By Defense             ",Fore.WHITE + Style.BRIGHT +"│")     
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[7]" + Fore.MAGENTA + "  Sort By Names               ",Fore.WHITE + Style.BRIGHT +"│")       
                print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

                try:
                    choice2 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-7): " + Fore.WHITE))
                except ValueError:
                    print(Fore.RED + "     It must be integer")

                if choice2 == 1:
                    sort_xp = sort_heroes.sort_hero_xp()
                    if sort_xp:
                        df = pd.DataFrame(sort_xp)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 2:
                    sort_gold = sort_heroes.sort_hero_gold()
                    if sort_gold:
                        df = pd.DataFrame(sort_gold)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 3:
                    sort_level = sort_heroes.sort_hero_level()
                    if sort_level:
                        df = pd.DataFrame(sort_level)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 4:
                    sort_health = sort_heroes.sort_hero_health()
                    if sort_health:
                        df = pd.DataFrame(sort_health)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 5:
                    sort_attack = sort_heroes.sort_hero_attack()
                    if sort_attack:
                        df = pd.DataFrame(sort_attack)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 6:
                    sort_defense = sort_heroes.sort_hero_defense()
                    if sort_defense:
                        df = pd.DataFrame(sort_defense)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No hero is added in the database yet")
                elif choice2 == 7:
                    sort_names = sort_heroes.sort_hero_names()
                    if sort_names:
                        df = pd.DataFrame(sort_names)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.BLUE + "     No hero is added in the database yet")
                else:
                    print(Fore.RED + "     Invalid option! please choose between 1 to 7")

            elif choice1 == 5:
                print(Fore.CYAN + "\n   [Opening Sorting Panel...]")
                print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
                print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "              SEARCHING            " + Fore.WHITE + " │")
                print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.MAGENTA + "  Search By ID                ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.MAGENTA + "  Search By Name              ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.MAGENTA + "  Search By Class             ",Fore.WHITE + Style.BRIGHT +"│")     
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.MAGENTA + "  Search By Level            ",Fore.WHITE + Style.BRIGHT +" │")       
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[5]" + Fore.MAGENTA + "  Search Highest XP Hero      ",Fore.WHITE + Style.BRIGHT +"│")       
                print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

                try:
                    choice2 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-5): " + Fore.WHITE))
                except ValueError:
                    print(Fore.RED + "     It must be integer")

                if choice2 == 1:
                    try:
                        id = int(input(Fore.YELLOW + "     Enter the ID of the Hero that you want to search: "))
                        search = search_heroes.search_hero_id(id)
                        if search != -1:
                            df = pd.DataFrame(search)
                            print(Fore.YELLOW + tabulate(df, headers="keys"))
                        else:
                            print(Fore.BLUE + "     Hero ID does not exist in the database")

                    except ValueError:
                        print(Fore.RED + "     ID must be integer")

                elif choice2 == 2:
                    name = input(Fore.YELLOW + "     Enter the name of the Hero that you want to search: ")
                    search = search_heroes.hero_name(name)

                    if search != -1:
                        df = pd.DataFrame(search)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     Hero name does not exists in the database")
                
                elif choice2 == 3:
                    hero_class = input(Fore.YELLOW + "Enter the class of the Hero: ")
                    search = search_heroes.all_hero_classes(hero_class)
                    if search != -1:
                        df = pd.DataFrame(search)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + f"     The heroes with hero class: {hero_class} does not exist in the database")

                elif choice2 == 4:
                    try:
                        level = int(input(Fore.YELLOW + "     Enter the level of the Hero: "))
                        search = search_heroes.all_hero_level(level)
                        if search != -1:
                            df = pd.DataFrame(search)
                            print(Fore.YELLOW + tabulate(df, headers="keys"))
                        else:
                            print(Fore.RED + f"     The heroes with level: {level} does not exist in the database")
                                                
                    except:
                        print(Fore.RED + "     Level of the Hero must be integer")

                elif choice2 == 5:
                    search = search_heroes.highest_xp_hero()
                    if search:
                        df = pd.DataFrame(search)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + "     No Hero is added in the database yet")
                                            

                else:
                    print(Fore.RED + "     Invalid option! please choose between 1 to 5")
            else:
                print(Fore.RED + "    Invalid option! please choose between 1 to 5")

            input(Fore.YELLOW + "\n   Press Enter to go back...")
        elif choice == "2":
            print(Fore.CYAN + "\n   [Opening Quests...]")
            print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
            print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "           QUESTS MANAGER           " + Fore.WHITE + "│")
            print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.WHITE + "  Add Quest                    │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.WHITE + "  Complete Quest               │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.WHITE + "  Delete Quest                 │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.WHITE + "  Show All Quests              │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[5]" + Fore.WHITE + "  Sorting                      │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[6]" + Fore.WHITE + "  Searching                    │")     
            print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

            try:
                choice1 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-3): " + Fore.WHITE))
            except ValueError:
                print(Fore.RED + "     It must be integer")
                continue

            if choice1 == 1:
                title = input(Fore.YELLOW + "     Enter the title of the Quest: ")
                description = input(Fore.YELLOW + "     Enter the description of the Quest: ")
                difficulty = input(Fore.YELLOW + "     Enter the difficulty of the Quest (Easy, Medium, Hard): ").lower()
                try:
                    reward_xp = int(input(Fore.YELLOW + "     Enter the reward XP of the Quest: ")) 
                    reward_gold = int(input(Fore.YELLOW + "     Enter the reward gold of the Quest: "))
                except ValueError:
                    print(Fore.RED + "     Reward XP and Reward Gold must be integers")
                assigned_hero = input(Fore.YELLOW + "     Enter the hero that you want to assign in the Quest: ")

                quest.add_quest(title=title, description=description, difficulty=difficulty, reward_xp=reward_xp, reward_gold=reward_gold, assigned_hero=assigned_hero)

            elif choice1 == 2:
                try:
                    id = int(input(Fore.YELLOW + "     Enter the ID of the quest that you want to complete: "))
                    quest.complete_quest(id)
                except ValueError:
                    print(Fore.RED + "     ID must be integer")

            elif choice1 == 3:
                id = input(Fore.YELLOW + "     Enter the ID of the quest that you want to delete: ")
                quest.delete_quest(id)

            elif choice1 == 4:
                all_quests = quest.show_all_quests()
                if all_quests:
                    df = pd.DataFrame(all_quests)
                    print(Fore.YELLOW + tabulate(df, headers="keys"))
                else:
                    print(Fore.RED + "     No Quest is added in the database yet")

            elif choice1 == 5:
                print(Fore.CYAN + "\n   [Opening Sorting Panel...]")
                print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
                print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "              SORTING              " + Fore.WHITE + " │")
                print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.MAGENTA + "  Sort By Difficulty          ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.MAGENTA + "  Sort By RewardXP            ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.MAGENTA + "  Sort By CompletionDate      ",Fore.WHITE + Style.BRIGHT +"│")  
                print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

                try:
                    choice2 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-3): " + Fore.WHITE))
                except ValueError: 
                    print(Fore.RED + "     It must be integer")
                    continue

                if choice2 == 1:
                    sorted = sort_quests.sort_quest_difficulties()
                    if sorted:
                        df = pd.DataFrame(sorted)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.BLUE + "     No Quest is added in the database yet")

                elif choice2 == 2:
                    sorted = sort_quests.sort_quest_reward_xp()
                    if sorted:
                        df = pd.DataFrame(sorted)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.BLUE + "     No Quest is added in the database yet")

                elif choice2 == 3:
                    sorted = sort_quests.sort_quest_completion_date()
                    if sorted:
                        df = pd.DataFrame(sorted)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.BLUE + "     No Quest is added in the database yet")

                else:
                    print(Fore.RED + "     Invalid option! please choose between 1 to 3")                           

            elif choice1 == 6:
                print(Fore.CYAN + "\n   [Opening Sorting Panel...]")
                print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
                print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "             SEARCHING             " + Fore.WHITE + " │")
                print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.MAGENTA + "  Search By ID                ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.MAGENTA + "  Search By Title             ",Fore.WHITE + Style.BRIGHT +"│")
                print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.MAGENTA + "  Search By Status            ",Fore.WHITE + Style.BRIGHT +"│")  
                print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")

                try:
                    choice2 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-3): " + Fore.WHITE))
                except ValueError: 
                    print(Fore.RED + "     It must be integer")
                    continue

                if choice2 == 1:
                    try:
                        id = int(input(Fore.YELLOW + "     Enter the QuestID that you want to search: "))
                        search = search_quests.search_quest_id(id)
                        if search != -1:
                            df = pd.DataFrame(search)
                            print(Fore.YELLOW + tabulate(df, headers="keys"))
                        else:
                            print(Fore.BLUE + f"     The QuestID: {id} does not exist in the database")
                    except ValueError:
                        print(Fore.RED + "     ID must be integer")

                elif choice2 == 2:
                    title = input(Fore.YELLOW + "  Enter the Quest title that you want to search: ")
                    search = search_quests.search_quest_id(id)
                    if search != -1:
                        df = pd.DataFrame(search)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + f"     The Quest with title: {title} does not found in the database")

                elif choice2 == 3:
                    status = input(Fore.YELLOW + "     Enter the Quest status that you want to search: ")
                    search = search_quests.search_quest_status(status)
                    if search != -1:
                        df = pd.DataFrame(search)
                        print(Fore.YELLOW + tabulate(df, headers="keys"))
                    else:
                        print(Fore.RED + f"     The Quest with status: {status} does not found in the database")

                else:
                    print(Fore.RED + "     Invalid option! please choose between 1 to 3")           
                                                        
            else:
                print(Fore.RED + "  Invalid option! please choose between 1 to 3")

            input(Fore.YELLOW + "\n   Press Enter to go back...")
        elif choice == "3":
            print(Fore.CYAN + "\n   [Opening Inventory...]")
            print(Fore.WHITE + Style.BRIGHT + "                  ┌────────────────────────────────────┐")
            print(Fore.WHITE + Style.BRIGHT + "                  │" + Fore.CYAN + "          INVENTORY MANAGER         "+ Fore.WHITE + "│")
            print(Fore.WHITE + Style.BRIGHT + "                  ├────────────────────────────────────┤")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[1]" + Fore.WHITE + "  Add Item                     │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[2]" + Fore.WHITE + "  Delete Item                  │")
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[3]" + Fore.WHITE + "  Update Item Quantity         │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[4]" + Fore.WHITE + "  Show All Items               │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[5]" + Fore.WHITE + "  Sort By Quantities           │")     
            print(Fore.WHITE + Style.BRIGHT + "                  │  " + Fore.YELLOW + "[6]" + Fore.WHITE + "  Search By Name               │")     
            print(Fore.WHITE + Style.BRIGHT + "                  └────────────────────────────────────┘\n")
            try:
                choice1 = int(input(Fore.MAGENTA + Style.BRIGHT + "   ➤ Select an option (1-6): " + Fore.WHITE))
            except ValueError:
                print(Fore.RED + "     It must be integer")
                continue

            if choice1 == 1:
                name = input(Fore.YELLOW + "     Enter the item name: ")
                type = input(Fore.YELLOW + "     Enter the item type (Consumable, Armor or Weapon): ").lower()
                try:
                    quantity = int(input(Fore.YELLOW + "     Enter the quantity of the item: "))
                    value = int(input(Fore.YELLOW + "     Enter the value of the item: "))
                    hero_id = int(input(Fore.YELLOW + "     Enter the Hero ID that you want to assign: "))
                except ValueError:
                    print(Fore.RED + "     Quantity, Value and HeroID must be integer")
                    continue

                inventory.add_item(item_name=name, item_type=type, quantity=quantity, value=value, hero_id=hero_id)

            elif choice1 == 2:
                try:
                    id = int(input(Fore.YELLOW + "     Enter the ID of the item that you want to delete: "))
                    inventory.delete_item(id)
                except ValueError:
                    print(Fore.RED + "     ID must be integer")
                    continue

            elif choice1 == 3:
                try:
                    id = int(input(Fore.YELLOW + "     Enter the ID of the item: "))
                    quantity = int(input(Fore.YELLOW + "     Enter the quantity that you want to update with old quantity: "))
                    inventory.update_item_quantity(id, quantity)
                except ValueError: 
                    print(Fore.RED + "     ID and Quantity must be integer")
                    continue

            elif choice1 == 4:
                items = inventory.show_all_items()
                if items:
                    df = pd.DataFrame(items)
                    print(Fore.YELLOW + tabulate(df, headers="keys"))
                else:
                    print(Fore.RED + "     No Item is added in the database yet")
                
            elif choice1 == 5:
                items = sort_heroes.sort_inventory_quantities()
                if items:
                    df = pd.DataFrame(items)
                    print(Fore.YELLOW + tabulate(df, headers="keys"))
                else:
                    print(Fore.RED + "     No Item is added in the database yet")

            elif choice1 == 6:
                name = input(Fore.YELLOW + "     Enter the item name that you want to search: ")
                search = search_heroes.search_item_name(name)
                if search != -1 :
                    df = pd.DataFrame(search)
                    print(Fore.YELLOW + tabulate(df, headers="keys"))
                else:
                    print(Fore.RED + f"     Item with name: {name} is not exist in the database")

            else:
                print(Fore.RED + "     Invalid option! please choose between 1 to 6")
            
                 
            input(Fore.YELLOW + "\n   Press Enter to go back...")

        elif choice == "4":
            print(Fore.CYAN + "\n   [Opening Statistics...]")
            data = statistics.show_statistic()
            if data:
                data1 = [data[0]]
                additional_data = [data[1]]
                df1 = pd.DataFrame(data1)
                df2 = pd.DataFrame(additional_data)
                print(Fore.CYAN +     tabulate(df1, headers="keys"))
                print(Fore.CYAN +     tabulate(df2, headers="keys"))
            else:
                print(Fore.RED + "     No Item is added in the database yet")
            
            input(Fore.YELLOW + "\n   Press Enter to go back...")
        elif choice == "5":
            print(Fore.RED + Style.BRIGHT + "\n   Vault closed. Bye, Commander!\n")
            break
        else:
            print(Fore.RED + "\n   Invalid option! 1 se 5 ke beech choose karo.")
            input(Fore.YELLOW + "   Press Enter to try again...")


if __name__ == "__main__":
    main()

# python -m Adventure_Vault.main