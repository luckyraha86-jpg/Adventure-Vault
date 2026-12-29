from Adventure_Vault.algorithms.searching import SearchHeroes

class Statistics(SearchHeroes):
    def show_statistic(self):
        heroes = self.load_heroes()
        items = self.load_items()
        quests = self.load_quests()

        completed_quests = [
            quest
            for quest in quests
            if quest["status"] == "completed"
        ]

        pending_quests = [
            quest
            for quest in quests
            if quest["status"] == "pending"
        ]

        total_gold_of_heroes = 0
        for hero in heroes:
            total_gold_of_heroes += hero["gold"]

        hero_classes = [
            hero["hero_class"]
            for hero in heroes
        ]

        a = {}

        for classes in hero_classes:
            if classes not in a:
                a[classes] = []
            a[classes].append(classes)
            a[classes].append(len(a[classes]))

        highest_xp_hero = self.highest_xp_hero()
            
        data = [{
            "total_heroes" : len(heroes),
            "total_quests" : len(quests),
            "total_inventory_items" : len(items),
            "completed_quests" : len(completed_quests),
            "pending_quests" : len(pending_quests),
            },
            {
            "highest_xp_hero" : highest_xp_hero[0]["name"],
            "total_gold_of_heroes" : total_gold_of_heroes,
            "most_popular_class" : max(a)
            }

        ]

        return data


# python -m Adventure_Vault.utilities.statistics
