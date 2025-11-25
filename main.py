import utils
import random
import pygame

def pass_time(time):
    time['month'] +=1
    if time['month'] > 3:
        time['season'] += 1
        time['month'] = 1
    if time['season'] > 3:
        time['year'] += 1
        time['season'] = 0
    return time

def init_player(initial_money):
    player = {}
    player['Money'] = initial_money
    player['personal'] = 100
    player['environmental'] = 100
    player['social'] = 100
    return player

def check_loss(player):
    if player['Money'] == 0 or player['personal'] == 0 or player['environmental'] == 0 or player['social'] == 0:
        return True
    else:
        return False

def event_selection(season, time):
    spring_events = []
    summer_events = []
    fall_events = []
    winter_events = []
    if time['month'] == 1:
        print("Choosing crops")
    else:
        if season == "Spring":
            print(f"spring_events")
        elif season == "Summer":
            print(f"summer_events")
        elif season == "Fall":
            print(f"fall_events")
        elif season == "Winter":
            print(f"winter_event")

        # event = random.choice(spring_events)


def main():
    while True:
        print("Welcome")
        print("Press enter to begin. ")
        input("")
        player = init_player(initial_money=500)
        seasons = ["Summer", "Fall", "Winter", "Spring"]
        time = {"year": 1,
               "month": 1,
               "season": 0}
        #green bar raises
        #description of in-world reason why you got the farm, where it is (american south east, etc.)
        lose = False
        while lose == False:
            utils.clear_screen()
            print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
            print(f"Money = {player['Money']} | Personal = {player['personal']} | Environmental = {player['environmental']} | Social = {player['social']}")
            event_selection(season=seasons[time['season']], time=time)
            choice = input("choose a choice")
            if choice == "spend":
                player['Money'] = 0
                print('spent all your money')
            print("result of choice")
            lose = check_loss(player)
            time = pass_time(time)
        print('you lost!')
        print("Play again? ")
        play_again = input("")
        if play_again == "y":
            pass
        elif play_again == "n":
            quit()
        

main()