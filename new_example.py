import pygame
import sys
import random
import time
from pygame.locals import *

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (100, 200, 100)
BROWN = (139, 69, 19)
BLUE = (100, 150, 255)
YELLOW = (255, 255, 0)
RED = (255, 100, 100)
LIGHT_BROWN = (205, 133, 63)
DARK_GREEN = (0, 100, 0)
LIGHT_GREEN = (144, 238, 144)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Farming Simulator')
clock = pygame.time.Clock()

# Fonts
title_font = pygame.font.SysFont('Arial', 48, bold=True)
header_font = pygame.font.SysFont('Arial', 32, bold=True)
text_font = pygame.font.SysFont('Arial', 24)
small_font = pygame.font.SysFont('Arial', 18)

class FarmGame:
    def __init__(self):
        self.reset_game()
        
    def reset_game(self):
        # Game state
        self.current_month = 0
        self.current_year = 1
        self.game_over = False
        self.game_won = False
        
        # Player stats
        self.economy = 50
        self.health = 50
        self.environment = 50
        self.social = 50
        
        # Resources
        self.money = 1000
        self.crops = 100
        self.livestock = 5
        
        # Events
        self.current_event = None
        self.event_choices = []
        self.event_result = ""
        
        # Define seasons
        self.seasons = ["Spring", "Summer", "Autumn", "Winter"]
        
        # Define events
        self.events = [
            {
                "name": "Drought",
                "description": "A severe drought has hit your region. Water is scarce and crops are suffering.",
                "choices": [
                    {"text": "Invest in irrigation systems", "effect": {"economy": -10, "environment": 5}},
                    {"text": "Pray for rain", "effect": {"economy": 0, "environment": -10, "social": 5}},
                    {"text": "Reduce water usage", "effect": {"economy": -5, "environment": 10}}
                ]
            },
            {
                "name": "Market Boom",
                "description": "Crop prices have skyrocketed due to high demand. You have an opportunity to sell.",
                "choices": [
                    {"text": "Sell half of your crops", "effect": {"economy": 15, "crops": -50}},
                    {"text": "Sell all your crops", "effect": {"economy": 25, "crops": -100}},
                    {"text": "Hold onto your crops", "effect": {"economy": 0}}
                ]
            },
            {
                "name": "Livestock Illness",
                "description": "Some of your livestock have fallen ill. They need immediate attention.",
                "choices": [
                    {"text": "Call the vet", "effect": {"economy": -15, "health": 10, "livestock": 2}},
                    {"text": "Treat them yourself", "effect": {"economy": -5, "health": -5, "livestock": 1}},
                    {"text": "Isolate the sick animals", "effect": {"health": -10, "livestock": -2}}
                ]
            },
            {
                "name": "Community Event",
                "description": "Your local community is organizing a farming fair. You're invited to participate.",
                "choices": [
                    {"text": "Participate actively", "effect": {"economy": -5, "social": 15}},
                    {"text": "Send a representative", "effect": {"social": 5}},
                    {"text": "Decline the invitation", "effect": {"social": -10}}
                ]
            },
            {
                "name": "Soil Degradation",
                "description": "Your soil quality has decreased due to intensive farming practices.",
                "choices": [
                    {"text": "Invest in soil restoration", "effect": {"economy": -10, "environment": 15}},
                    {"text": "Use chemical fertilizers", "effect": {"economy": -5, "environment": -10, "crops": 10}},
                    {"text": "Ignore the problem", "effect": {"environment": -15, "crops": -10}}
                ]
            },
            {
                "name": "Equipment Breakdown",
                "description": "Your main tractor has broken down during harvest season.",
                "choices": [
                    {"text": "Buy a new one", "effect": {"economy": -20, "crops": 10}},
                    {"text": "Repair it", "effect": {"economy": -10, "crops": 5}},
                    {"text": "Rent equipment", "effect": {"economy": -5, "crops": 2}}
                ]
            },
            {
                "name": "Personal Health Issue",
                "description": "You've been working too hard and your health is suffering.",
                "choices": [
                    {"text": "Take a break", "effect": {"health": 15, "economy": -5}},
                    {"text": "Push through it", "effect": {"health": -15, "economy": 5}},
                    {"text": "Hire temporary help", "effect": {"health": 5, "economy": -10}}
                ]
            },
            {
                "name": "Government Subsidy",
                "description": "The government is offering subsidies for sustainable farming practices.",
                "choices": [
                    {"text": "Apply for the subsidy", "effect": {"economy": 15, "environment": 10}},
                    {"text": "Ignore the opportunity", "effect": {"economy": 0}},
                    {"text": "Invest the time in improving practices", "effect": {"economy": 5, "environment": 15}}
                ]
            }
        ]
        
        # Special events for certain months
        self.special_events = {
            2: {  # Spring planting
                "name": "Spring Planting",
                "description": "It's time to plant your spring crops. What will you focus on?",
                "choices": [
                    {"text": "Plant cash crops", "effect": {"economy": 10, "environment": -5, "crops": 50}},
                    {"text": "Plant diverse crops", "effect": {"economy": 5, "environment": 10, "crops": 30}},
                    {"text": "Focus on soil health", "effect": {"economy": 0, "environment": 15, "crops": 20}}
                ]
            },
            5: {  # Summer harvest
                "name": "Summer Harvest",
                "description": "Your summer crops are ready for harvest. How will you proceed?",
                "choices": [
                    {"text": "Harvest everything", "effect": {"economy": 15, "environment": -5, "crops": 80}},
                    {"text": "Selective harvesting", "effect": {"economy": 10, "environment": 5, "crops": 60}},
                    {"text": "Leave some for biodiversity", "effect": {"economy": 5, "environment": 10, "crops": 40}}
                ]
            },
            8: {  # Autumn preparation
                "name": "Autumn Preparation",
                "description": "Autumn is here. Time to prepare for the colder months ahead.",
                "choices": [
                    {"text": "Invest in infrastructure", "effect": {"economy": -10, "health": 5, "livestock": 2}},
                    {"text": "Focus on storage", "effect": {"economy": -5, "crops": 20}},
                    {"text": "Prepare for winter crops", "effect": {"economy": -8, "environment": 5, "crops": 10}}
                ]
            },
            11: {  # Winter planning
                "name": "Winter Planning",
                "description": "Winter is a time for planning next year's strategy.",
                "choices": [
                    {"text": "Attend farming conferences", "effect": {"economy": -5, "social": 10}},
                    {"text": "Research new techniques", "effect": {"economy": -3, "environment": 10}},
                    {"text": "Rest and recover", "effect": {"health": 15, "social": 5}}
                ]
            }
        }
        
        # Start with the first event immediately
        self.advance_month()
    
    def advance_month(self):
        if self.game_over or self.game_won:
            return
            
        self.current_month += 1
        if self.current_month >= 12:
            self.current_month = 0
            self.current_year += 1
            
        # Generate monthly income and expenses
        self.money += 50 + (self.economy // 5)
        self.crops += 10 + (self.environment // 10)
        
        # Small random fluctuations
        self.economy += random.randint(-2, 2)
        self.health += random.randint(-2, 2)
        self.environment += random.randint(-2, 2)
        self.social += random.randint(-2, 2)
        
        # Check for game over conditions
        if self.economy <= 0 or self.health <= 0 or self.environment <= 0 or self.social <= 0:
            self.game_over = True
            return
            
        # Check for win condition (survive 5 years with all stats above 40)
        if self.current_year > 5 and self.economy > 40 and self.health > 40 and self.environment > 40 and self.social > 40:
            self.game_won = True
            return
            
        # Generate event for this month
        if self.current_month in self.special_events:
            self.current_event = self.special_events[self.current_month]
        else:
            self.current_event = random.choice(self.events)
            
        self.event_choices = self.current_event["choices"]
        self.event_result = ""
    
    def make_choice(self, choice_index):
        if self.game_over or self.game_won or not self.current_event:
            return
            
        choice = self.event_choices[choice_index]
        effect = choice["effect"]
        
        # Apply effects
        for stat, value in effect.items():
            if stat == "economy":
                self.economy += value
            elif stat == "health":
                self.health += value
            elif stat == "environment":
                self.environment += value
            elif stat == "social":
                self.social += value
            elif stat == "money":
                self.money += value
            elif stat == "crops":
                self.crops += value
            elif stat == "livestock":
                self.livestock += value
        
        # Ensure stats stay within bounds
        self.economy = max(0, min(100, self.economy))
        self.health = max(0, min(100, self.health))
        self.environment = max(0, min(100, self.environment))
        self.social = max(0, min(100, self.social))
        
        # Set result message
        self.event_result = f"You chose: {choice['text']}"
        
        # Clear event after choice is made
        self.current_event = None
    
    def draw(self):
        screen.fill(LIGHT_GREEN)
        
        # Draw farm background
        pygame.draw.rect(screen, BROWN, (50, 400, 700, 150))  # Field
        pygame.draw.rect(screen, BLUE, (600, 300, 150, 100))  # Barn
        pygame.draw.rect(screen, DARK_GREEN, (100, 350, 100, 50))  # Crop area
        pygame.draw.rect(screen, DARK_GREEN, (250, 350, 100, 50))  # Crop area
        pygame.draw.rect(screen, DARK_GREEN, (400, 350, 100, 50))  # Crop area
        
        # Draw stats panel
        pygame.draw.rect(screen, WHITE, (50, 50, 700, 120), 0, 10)
        pygame.draw.rect(screen, BLACK, (50, 50, 700, 120), 2, 10)
        
        # Draw title and time
        title_text = title_font.render("Farming Simulator", True, DARK_GREEN)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, 10))
        
        season = self.seasons[self.current_month // 3]
        time_text = header_font.render(f"Year {self.current_year}, {season} (Month {self.current_month + 1})", True, BLACK)
        screen.blit(time_text, (SCREEN_WIDTH // 2 - time_text.get_width() // 2, 70))
        
        # Draw stats
        stats_y = 180
        stat_height = 30
        stat_width = 200
        
        # Economy
        pygame.draw.rect(screen, RED, (100, stats_y, stat_width, stat_height), 1)
        pygame.draw.rect(screen, RED, (100, stats_y, int(stat_width * self.economy / 100), stat_height))
        economy_text = small_font.render(f"Economy: {self.economy}", True, BLACK)
        screen.blit(economy_text, (110, stats_y + 5))
        
        # Health
        pygame.draw.rect(screen, GREEN, (100, stats_y + 40, stat_width, stat_height), 1)
        pygame.draw.rect(screen, GREEN, (100, stats_y + 40, int(stat_width * self.health / 100), stat_height))
        health_text = small_font.render(f"Health: {self.health}", True, BLACK)
        screen.blit(health_text, (110, stats_y + 45))
        
        # Environment
        pygame.draw.rect(screen, BLUE, (100, stats_y + 80, stat_width, stat_height), 1)
        pygame.draw.rect(screen, BLUE, (100, stats_y + 80, int(stat_width * self.environment / 100), stat_height))
        environment_text = small_font.render(f"Environment: {self.environment}", True, BLACK)
        screen.blit(environment_text, (110, stats_y + 85))
        
        # Social
        pygame.draw.rect(screen, YELLOW, (100, stats_y + 120, stat_width, stat_height), 1)
        pygame.draw.rect(screen, YELLOW, (100, stats_y + 120, int(stat_width * self.social / 100), stat_height))
        social_text = small_font.render(f"Social: {self.social}", True, BLACK)
        screen.blit(social_text, (110, stats_y + 125))
        
        # Resources
        resources_y = 180
        resources_x = 450
        
        money_text = text_font.render(f"Money: ${self.money}", True, BLACK)
        screen.blit(money_text, (resources_x, resources_y))
        
        crops_text = text_font.render(f"Crops: {self.crops} units", True, BLACK)
        screen.blit(crops_text, (resources_x, resources_y + 40))
        
        livestock_text = text_font.render(f"Livestock: {self.livestock} animals", True, BLACK)
        screen.blit(livestock_text, (resources_x, resources_y + 80))
        
        # Draw event or result
        if self.current_event:
            # Draw event panel
            pygame.draw.rect(screen, WHITE, (50, 320, 700, 200), 0, 10)
            pygame.draw.rect(screen, BLACK, (50, 320, 700, 200), 2, 10)
            
            event_title = header_font.render(self.current_event["name"], True, BLACK)
            screen.blit(event_title, (SCREEN_WIDTH // 2 - event_title.get_width() // 2, 340))
            
            # Wrap event description
            desc_lines = self.wrap_text(self.current_event["description"], text_font, 650)
            for i, line in enumerate(desc_lines):
                desc_text = text_font.render(line, True, BLACK)
                screen.blit(desc_text, (80, 390 + i * 30))
            
            # Draw choices
            for i, choice in enumerate(self.event_choices):
                choice_rect = pygame.Rect(100, 450 + i * 40, 600, 30)
                pygame.draw.rect(screen, LIGHT_BROWN, choice_rect, 0, 5)
                pygame.draw.rect(screen, BLACK, choice_rect, 1, 5)
                
                choice_text = small_font.render(f"{i+1}. {choice['text']}", True, BLACK)
                screen.blit(choice_text, (choice_rect.x + 10, choice_rect.y + 5))
        
        elif self.event_result:
            # Draw result panel
            pygame.draw.rect(screen, WHITE, (50, 320, 700, 100), 0, 10)
            pygame.draw.rect(screen, BLACK, (50, 320, 700, 100), 2, 10)
            
            result_text = text_font.render(self.event_result, True, BLACK)
            screen.blit(result_text, (SCREEN_WIDTH // 2 - result_text.get_width() // 2, 350))
            
            continue_text = text_font.render("Press SPACE to continue to next month", True, BLACK)
            screen.blit(continue_text, (SCREEN_WIDTH // 2 - continue_text.get_width() // 2, 390))
        
        # Draw game over or win screen
        if self.game_over:
            self.draw_game_over()
        elif self.game_won:
            self.draw_win_screen()
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        game_over_text = title_font.render("GAME OVER", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 200))
        
        if self.economy <= 0:
            reason_text = text_font.render("Your farm went bankrupt!", True, WHITE)
        elif self.health <= 0:
            reason_text = text_font.render("Your health deteriorated too much!", True, WHITE)
        elif self.environment <= 0:
            reason_text = text_font.render("You destroyed the environment!", True, WHITE)
        else:
            reason_text = text_font.render("You lost all social connections!", True, WHITE)
            
        screen.blit(reason_text, (SCREEN_WIDTH // 2 - reason_text.get_width() // 2, 280))
        
        restart_text = text_font.render("Press R to restart", True, WHITE)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 350))
    
    def draw_win_screen(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        win_text = title_font.render("YOU WON!", True, GREEN)
        screen.blit(win_text, (SCREEN_WIDTH // 2 - win_text.get_width() // 2, 200))
        
        congrats_text = text_font.render("You successfully managed your farm for 5 years!", True, WHITE)
        screen.blit(congrats_text, (SCREEN_WIDTH // 2 - congrats_text.get_width() // 2, 280))
        
        stats_text = text_font.render(f"Final Stats - Economy: {self.economy}, Health: {self.health}, Environment: {self.environment}, Social: {self.social}", True, WHITE)
        screen.blit(stats_text, (SCREEN_WIDTH // 2 - stats_text.get_width() // 2, 320))
        
        restart_text = text_font.render("Press R to restart", True, WHITE)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 370))
    
    def wrap_text(self, text, font, max_width):
        words = text.split(' ')
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            test_width = font.size(test_line)[0]
            
            if test_width <= max_width:
                current_line.append(word)
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
                
        if current_line:
            lines.append(' '.join(current_line))
            
        return lines

# Main game loop
def main():
    game = FarmGame()
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                elif event.key == K_r and (game.game_over or game.game_won):
                    game.reset_game()
                elif event.key == K_SPACE and game.event_result and not game.game_over and not game.game_won:
                    game.advance_month()
                elif event.key in [K_1, K_2, K_3] and game.current_event and not game.game_over and not game.game_won:
                    choice_index = event.key - K_1
                    if choice_index < len(game.event_choices):
                        game.make_choice(choice_index)
        
        game.draw()
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()