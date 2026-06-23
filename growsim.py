import random

class Plant:
    def __init__(self, name, yield_amount, growth_stages):
        self.name = name
        self.yield_amount = yield_amount
        self.growth_stages = growth_stages
        self.current_growth_stage = 0
        self.harvestable = False

    def grow(self):
        if self.current_growth_stage < len(self.growth_stages) - 1:
            self.current_growth_stage += 1
            print(f"{self.name} has reached the next growth stage.")
            
            if self.current_growth_stage == len(self.growth_stages) - 1:
                self.harvestable = True
                print(f"{self.name} is ready to be harvested!")

    def harvest(self):
        if self.harvestable:
            print(f"{self.yield_amount} of {self.name} has been harvested.")
            return self.yield_amount
        else:
            print(f"{self.name} is not ready to be harvested yet.")
            return 0

class Tomato(Plant):
    def __init__(self):
        self.name = "tomato"
        self.yield_amount = 8
        self.growth_stages = ["seed", "sprout", "plant", "flower", "fruit", "harvest"]
        self.current_growth_stage = 0
        self.harvestable = False

class Carrot(Plant):
    def __init__(self):
        self.name = "carrot"
        self.yield_amount = 2
        self.growth_stages = ["seed", "sprout", "plant", "harvest"]
        self.current_growth_stage = 0
        self.harvestable = False

class Potato(Plant):
    def __init__(self):
        self.name = "potato"
        self.yield_amount = 10
        self.growth_stages = ["seed", "sprout", "plant", "tubers", "harvest"]
        self.current_growth_stage = 0
        self.harvestable = False

class Cucumber(Plant):
    def __init__(self):
        self.name = "cucumber"
        self.yield_amount = 4
        self.growth_stages = ["seed", "sprout", "plant", "flower", "harvest"]
        self.current_growth_stage = 0
        self.harvestable = False

class Strawberry(Plant):
    def __init__(self):
        self.name = "strawberry"
        self.yield_amount = 5
        self.growth_stages = ["seed", "sprout", "plant", "flower", "berries", "harvest"]
        self.current_growth_stage = 0
        self.harvestable = False

class Gardener:
    def __init__(self, name):
        self.name = name
        self.planted_plants = []
        self.inventory = {}

    def plant_seed(self, plant_type):
        plant_classes = {
            "tomato": Tomato,
            "carrot": Carrot,
            "potato": Potato,
            "cucumber": Cucumber,
            "strawberry": Strawberry
        }

        if plant_type in plant_classes:
            plant = plant_classes[plant_type]()
            self.planted_plants.append(plant)
            print(f"{self.name} has planted {plant.name}!")

    def tend_plants(self):
        for plant in self.planted_plants:
            plant.grow()

    def harvest_plants(self):
        harvested = []
        for plant in self.planted_plants:
            if plant.harvestable:
                yield_amount = plant.harvest()
                self.inventory[plant.name] = self.inventory.get(plant.name, 0) + yield_amount
                harvested.append(plant)

        for plant in harvested:
            self.planted_plants.remove(plant)

        if not harvested:
            print("there are no plants ready to be harvested.")

    def search_for_seeds(self):
        seed_options = ["tomato", "carrot", "potato", "cucumber", "strawberry"]
        found_seed = random.choice(seed_options)
        self.inventory[found_seed] = self.inventory.get(found_seed, 0) + 1
        print(f"{self.name} has found {found_seed} seeds!")

def game_loop():
    name = input("input your name: ")
    player = Gardener(name)
    
    while True:
        print("\nChoose what to do:\n1. Plant\n2. Check your plants\n3. Harvest\n4. Find seeds\n5. Check your inventory\n6. Exit")

        choice = input("input your choice: ")

        if choice == "1":
            print("possible seeds:", list(player.inventory.keys()))
            plant_type = input("which seed would you like to plant? ").lower()
            if plant_type in player.inventory and player.inventory[plant_type] > 0:
                player.inventory[plant_type] -= 1
                player.plant_seed(plant_type)
            else:
                print("you do not own this seed.")

        elif choice == "2":
            player.tend_plants()

        elif choice == "3":
            player.harvest_plants()

        elif choice == "4":
            player.search_for_seeds()

        elif choice == "5":
            print("your inventory:", player.inventory)

        elif choice == "6":
            print("exiting your garden...")
            break

if __name__ == "__main__":
    game_loop()
