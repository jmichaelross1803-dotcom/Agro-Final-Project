import random
import time

class FarmGame:
    def __init__(self):
        self.economic = 50
        self.environmental = 50
        self.social = 50
        self.personal = 50
        self.money = 1000
        self.day = 1
        self.game_over = False
        self.weather = "sunny"
        self.weather_effects = {
            "sunny": {"crop_growth": 1.2, "animal_health": 1.0},
            "rainy": {"crop_growth": 1.5, "animal_health": 0.9},
            "stormy": {"crop_growth": 0.7, "animal_health": 0.8},
            "drought": {"crop_growth": 0.5, "animal_health": 0.7}
        }
        
    def display_stats(self):
        print(f"\n--- Day {self.day} ---")
        print(f"Economic: {self.economic}/100")
        print(f"Environmental: {self.environmental}/100")
        print(f"Social: {self.social}/100")
        print(f"Personal: {self.personal}/100")
        print(f"Money: ${self.money}")
        print(f"Weather: {self.capitalize_first(self.weather)}")
        
    def capitalize_first(self, text):
        return text[0].upper() + text[1:]
        
    def check_game_over(self):
        if (self.economic <= 0 or self.environmental <= 0 or 
            self.social <= 0 or self.personal <= 0 or self.money <= 0):
            self.game_over = True
            return True
        return False
        
    def random_event(self):
        #make events more likely based on scores
        events = [
            {
                "name": "Market Price Increase",
                "description": "Crop prices have increased due to high demand!",
                "effect": {"economic": 10, "money": 200}
            },
            {
                "name": "Soil Erosion",
                "description": "Heavy rains have caused soil erosion on your farm.",
                "effect": {"environmental": -15, "economic": -5}
            },
            {
                "name": "Community Support",
                "description": "Local community volunteers help with farm work.",
                "effect": {"social": 10, "personal": 5}
            },
            {
                "name": "Equipment Breakdown",
                "description": "Your tractor has broken down and needs expensive repairs.",
                "effect": {"economic": -10, "money": -300, "personal": -5}
            },
            {
                "name": "Wildlife Habitat",
                "description": "You've created a natural habitat for local wildlife.",
                "effect": {"environmental": 15, "social": 5}
            },
            {
                "name": "Farmers Market Success",
                "description": "Your products are a hit at the local farmers market!",
                "effect": {"economic": 10, "social": 10, "money": 150}
            },
            {
                "name": "Exhaustion",
                "description": "You've been working too hard without rest.",
                "effect": {"personal": -15, "social": -5}
            }
        ]
        
        if random.random() < 0.3:  # 30% chance of an event
            event = random.choice(events)
            print(f"\n--- Random Event: {event['name']} ---")
            print(event['description'])
            
            for stat, value in event['effect'].items():
                if stat == "money":
                    self.money += value
                else:
                    setattr(self, stat, max(0, min(100, getattr(self, stat) + value)))
    
    def change_weather(self):
        weather_types = ["sunny", "rainy", "stormy", "drought"]
        self.weather = random.choice(weather_types)
        #add weather variation based on a chosen location at the beginning?
    
    def apply_weather_effects(self):
        effects = self.weather_effects[self.weather]
        # Weather affects crop yields and animal products
        if random.random() < 0.5:  # 50% chance of weather affecting income
            weather_income_effect = random.randint(-50, 50) * (effects["crop_growth"] - 1)
            self.money += int(weather_income_effect)
            
            if weather_income_effect > 0:
                print(f"The {self.weather} weather has been good for your crops!")
            elif weather_income_effect < 0:
                print(f"The {self.weather} weather has hurt your crop yields.")
    
    def show_actions(self):
        #TODO make a set of problems per season, display a problem with actions to take in the face of the problem
        print("\nAvailable Actions:")
        actions = [
            {"name": "Plant Crops", "desc": "Plant sustainable crops (costs $100)", 
             "effect": {"economic": 5, "environmental": 5, "personal": -5, "money": -100}},
            {"name": "Use Pesticides", "desc": "Use chemical pesticides to protect crops", 
             "effect": {"economic": 10, "environmental": -15, "money": -50}},
            {"name": "Invest in Solar", "desc": "Install solar panels (costs $300)", 
             "effect": {"economic": -5, "environmental": 20, "money": -300}},
            {"name": "Host Farm Tour", "desc": "Host an educational tour for locals", 
             "effect": {"social": 15, "personal": 5, "economic": 5, "money": 50}},
            {"name": "Take a Day Off", "desc": "Rest and recover", 
             "effect": {"personal": 15, "economic": -5, "social": -5}},
            {"name": "Sell at Market", "desc": "Sell your products at the local market", 
             "effect": {"economic": 10, "social": 5, "money": 200, "personal": -5}},
            {"name": "Volunteer", "desc": "Volunteer in the community", 
             "effect": {"social": 15, "personal": 5, "economic": -5}},
            {"name": "Expand Farm", "desc": "Buy more land (costs $500)", 
             "effect": {"economic": 15, "environmental": -10, "money": -500}},
            {"name": "Next Day", "desc": "Continue to the next day", 
             "effect": {}}
        ]
        
        for i, action in enumerate(actions, 1):
            print(f"{i}. {action['name']} - {action['desc']}")
            
        return actions
    
    def apply_action(self, action):
        for stat, value in action['effect'].items():
            if stat == "money":
                self.money += value
            else:
                current_value = getattr(self, stat)
                setattr(self, stat, max(0, min(100, current_value + value)))
    
    def play(self):
        print("Welcome to Farm Life Balance!")
        print("Manage your farm while balancing Economic, Environmental, Social, and Personal aspects.")
        print("Your goal is to keep all metrics above 0 for as long as possible.")
        print("Each day, choose actions that will affect your farm and well-being.\n")
        
        while not self.game_over:
            self.display_stats()
            self.random_event()
            
            if self.check_game_over():
                break
                
            self.apply_weather_effects()
            
            if self.check_game_over():
                break
                
            actions = self.show_actions()
            
            try:
                choice = int(input("\nChoose an action (1-9): "))
                if 1 <= choice <= 9:
                    if choice == 9:  # Next day
                        self.day += 1
                        self.change_weather()
                        # Daily costs
                        self.money -= 50
                        if self.money < 0:
                            print("You're in debt! Your economic situation is deteriorating.")
                            self.economic -= 10
                    else:
                        selected_action = actions[choice-1]
                        if self.money + selected_action['effect'].get('money', 0) < 0:
                            print("You don't have enough money for this action!")
                            continue
                        self.apply_action(selected_action)
                        self.day += 1
                        self.change_weather()
                        # Daily costs
                        self.money -= 50
                else:
                    print("Invalid choice. Please select a number between 1 and 9.")
            except ValueError:
                print("Invalid input. Please enter a number.")
            
            # Small delay for better gameplay experience
            time.sleep(1)
        
        # Game over message
        print("\n--- Game Over ---")
        print(f"You managed your farm for {self.day} days.")
        
        if self.economic <= 0:
            print("Your farm went bankrupt.")
        if self.environmental <= 0:
            print("Your farming practices destroyed the local environment.")
        if self.social <= 0:
            print("You became isolated from your community.")
        if self.personal <= 0:
            print("You suffered from burnout and poor health.")
        if self.money <= 0:
            print("You ran out of money.")
        
        print("\nFinal Stats:")
        self.display_stats()

# Run the game
if __name__ == "__main__":
    game = FarmGame()
    game.play()