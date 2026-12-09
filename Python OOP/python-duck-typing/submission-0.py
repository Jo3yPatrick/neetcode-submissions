class SpiderMan:
    def attack(self) -> str:
        return "Web Shooter!"
    
    def defend(self) -> str:
        return "Spider Sense!"

# TODO: Create the BlackWidow class with attack() and defend() methods
class BlackWidow:
    def attack(self):
        return "Widow's Bite!"

    def defend(self):
        return "Acrobatic Dodge!"
# TODO: Create the battle_sequence() function
try:
    def battle_sequence(hero):
        print(hero.attack())
        print(hero.defend())
except Exception as e:
    print(f"Error: {e}")


# Don't modify the code below
spider_man = SpiderMan()
black_widow = BlackWidow()

battle_sequence(spider_man)
battle_sequence(black_widow)
