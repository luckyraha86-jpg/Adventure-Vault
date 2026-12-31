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

        class_counts = {}

        for hero_class in hero_classes:
            if hero_class not in class_counts:
                class_counts[hero_class] = 0

            class_counts[hero_class] += 1
            
        most_popular_class = (
            max(class_counts, key=class_counts.get)
            if class_counts else "N/A"
        )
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
            "most_popular_class" : most_popular_class
            }

        ]

        return data

