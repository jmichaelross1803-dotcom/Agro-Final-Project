import pygame
import sys
import random
import time
from pygame.locals import *

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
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
LIGHT_GREEN = (200, 230, 200)
DARK_BROWN = (101, 67, 33)
LIGHT_BLUE = (200, 220, 255)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Farming Simulator')
clock = pygame.time.Clock()

# Fonts
title_font = pygame.font.SysFont('Arial', 52, bold=True)
header_font = pygame.font.SysFont('Arial', 36, bold=True)
text_font = pygame.font.SysFont('Arial', 26)
small_font = pygame.font.SysFont('Arial', 20)
choice_font = pygame.font.SysFont('Arial', 22)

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
        # Draw background
        screen.fill(LIGHT_GREEN)
        
        # Draw header with title and time
        pygame.draw.rect(screen, DARK_GREEN, (0, 0, SCREEN_WIDTH, 100))
        pygame.draw.rect(screen, WHITE, (0, 100, SCREEN_WIDTH, 60))
        
        # Title
        title_text = title_font.render("Farming Simulator", True, WHITE)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, 30))
        
        # Time and season
        season = self.seasons[self.current_month // 3]
        time_text = header_font.render(f"Year {self.current_year}, {season} (Month {self.current_month + 1})", True, DARK_GREEN)
        screen.blit(time_text, (SCREEN_WIDTH // 2 - time_text.get_width() // 2, 110))
        
        # Main content area
        content_y = 170
        
        # Draw stats panel
        stats_panel = pygame.Rect(50, content_y, 800, 120)
        pygame.draw.rect(screen, WHITE, stats_panel, 0, 15)
        pygame.draw.rect(screen, DARK_BROWN, stats_panel, 3, 15)
        
        # Draw stats with better spacing
        stats_y = content_y + 20
        stat_height = 25
        stat_width = 300
        
        # Economy
        pygame.draw.rect(screen, (200, 200, 200), (100, stats_y, stat_width, stat_height), 0, 5)
        pygame.draw.rect(screen, RED, (100, stats_y, int(stat_width * self.economy / 100), stat_height), 0, 5)
        pygame.draw.rect(screen, BLACK, (100, stats_y, stat_width, stat_height), 1, 5)
        economy_text = small_font.render(f"Economy: {self.economy}/100", True, BLACK)
        screen.blit(economy_text, (110, stats_y + 3))
        
        # Health
        pygame.draw.rect(screen, (200, 200, 200), (100, stats_y + 35, stat_width, stat_height), 0, 5)
        pygame.draw.rect(screen, GREEN, (100, stats_y + 35, int(stat_width * self.health / 100), stat_height), 0, 5)
        pygame.draw.rect(screen, BLACK, (100, stats_y + 35, stat_width, stat_height), 1, 5)
        health_text = small_font.render(f"Health: {self.health}/100", True, BLACK)
        screen.blit(health_text, (110, stats_y + 38))
        
        # Environment
        pygame.draw.rect(screen, (200, 200, 200), (100, stats_y + 70, stat_width, stat_height), 0, 5)
        pygame.draw.rect(screen, BLUE, (100, stats_y + 70, int(stat_width * self.environment / 100), stat_height), 0, 5)
        pygame.draw.rect(screen, BLACK, (100, stats_y + 70, stat_width, stat_height), 1, 5)
        environment_text = small_font.render(f"Environment: {self.environment}/100", True, BLACK)
        screen.blit(environment_text, (110, stats_y + 73))
        
        # Social
        pygame.draw.rect(screen, (200, 200, 200), (500, stats_y, stat_width, stat_height), 0, 5)
        pygame.draw.rect(screen, YELLOW, (500, stats_y, int(stat_width * self.social / 100), stat_height), 0, 5)
        pygame.draw.rect(screen, BLACK, (500, stats_y, stat_width, stat_height), 1, 5)
        social_text = small_font.render(f"Social: {self.social}/100", True, BLACK)
        screen.blit(social_text, (510, stats_y + 3))
        
        # Resources
        resources_y = stats_y + 35
        money_text = text_font.render(f"Money: ${self.money}", True, BLACK)
        screen.blit(money_text, (510, resources_y))
        
        crops_text = text_font.render(f"Crops: {self.crops} units", True, BLACK)
        screen.blit(crops_text, (510, resources_y + 35))
        
        livestock_text = text_font.render(f"Livestock: {self.livestock} animals", True, BLACK)
        screen.blit(livestock_text, (510, resources_y + 70))
        
        # Draw event or result
        event_panel_y = content_y + 140
        
        if self.current_event:
            # Draw event panel
            event_panel = pygame.Rect(50, event_panel_y, 800, 350)
            pygame.draw.rect(screen, LIGHT_BLUE, event_panel, 0, 15)
            pygame.draw.rect(screen, DARK_BROWN, event_panel, 3, 15)
            
            event_title = header_font.render(self.current_event["name"], True, DARK_GREEN)
            screen.blit(event_title, (SCREEN_WIDTH // 2 - event_title.get_width() // 2, event_panel_y + 20))
            
            # Event description
            desc_lines = self.wrap_text(self.current_event["description"], text_font, 750)
            for i, line in enumerate(desc_lines):
                desc_text = text_font.render(line, True, BLACK)
                screen.blit(desc_text, (80, event_panel_y + 70 + i * 35))
            
            # Draw choices with better spacing
            choices_start_y = event_panel_y + 70 + len(desc_lines) * 35 + 20
            
            for i, choice in enumerate(self.event_choices):
                choice_rect = pygame.Rect(100, choices_start_y + i * 70, 700, 60)
                pygame.draw.rect(screen, LIGHT_BROWN, choice_rect, 0, 10)
                pygame.draw.rect(screen, DARK_BROWN, choice_rect, 2, 10)
                
                # Choice number
                choice_num = header_font.render(f"{i+1}", True, DARK_BROWN)
                screen.blit(choice_num, (choice_rect.x + 20, choice_rect.y + choice_rect.height//2 - choice_num.get_height()//2))
                
                # Choice text with wrapping
                choice_lines = self.wrap_text(choice['text'], choice_font, 550)
                for j, line in enumerate(choice_lines):
                    choice_text = choice_font.render(line, True, BLACK)
                    screen.blit(choice_text, (choice_rect.x + 60, choice_rect.y + 15 + j * 25))
        
        elif self.event_result:
            # Draw result panel
            result_panel = pygame.Rect(50, event_panel_y, 800, 200)
            pygame.draw.rect(screen, WHITE, result_panel, 0, 15)
            pygame.draw.rect(screen, DARK_BROWN, result_panel, 3, 15)
            
            result_text = text_font.render(self.event_result, True, BLACK)
            screen.blit(result_text, (SCREEN_WIDTH // 2 - result_text.get_width() // 2, event_panel_y + 50))
            
            continue_text = text_font.render("Press SPACE to continue to next month", True, DARK_GREEN)
            screen.blit(continue_text, (SCREEN_WIDTH // 2 - continue_text.get_width() // 2, event_panel_y + 120))
        
        # Draw game over or win screen
        if self.game_over:
            self.draw_game_over()
        elif self.game_won:
            self.draw_win_screen()
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        game_over_panel = pygame.Rect(150, 200, 600, 300)
        pygame.draw.rect(screen, WHITE, game_over_panel, 0, 20)
        pygame.draw.rect(screen, RED, game_over_panel, 4, 20)
        
        game_over_text = title_font.render("GAME OVER", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 250))
        
        if self.economy <= 0:
            reason_text = text_font.render("Your farm went bankrupt!", True, BLACK)
        elif self.health <= 0:
            reason_text = text_font.render("Your health deteriorated too much!", True, BLACK)
        elif self.environment <= 0:
            reason_text = text_font.render("You destroyed the environment!", True, BLACK)
        else:
            reason_text = text_font.render("You lost all social connections!", True, BLACK)
            
        screen.blit(reason_text, (SCREEN_WIDTH // 2 - reason_text.get_width() // 2, 320))
        
        restart_text = text_font.render("Press R to restart", True, DARK_GREEN)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 380))
    
    def draw_win_screen(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        win_panel = pygame.Rect(150, 200, 600, 350)
        pygame.draw.rect(screen, WHITE, win_panel, 0, 20)
        pygame.draw.rect(screen, GREEN, win_panel, 4, 20)
        
        win_text = title_font.render("YOU WON!", True, GREEN)
        screen.blit(win_text, (SCREEN_WIDTH // 2 - win_text.get_width() // 2, 250))
        
        congrats_text = text_font.render("You successfully managed your farm for 5 years!", True, BLACK)
        screen.blit(congrats_text, (SCREEN_WIDTH // 2 - congrats_text.get_width() // 2, 320))
        
        stats_text = text_font.render(f"Final Stats - Economy: {self.economy}, Health: {self.health}, Environment: {self.environment}, Social: {self.social}", True, BLACK)
        screen.blit(stats_text, (SCREEN_WIDTH // 2 - stats_text.get_width() // 2, 360))
        
        restart_text = text_font.render("Press R to restart", True, DARK_GREEN)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 410))
    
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