def pass_time(time):
    time['month'] +=1
    if time['month'] > 3:
        time['season'] += 1
        time['month'] = 1
    if time['season'] > 3:
        time['year'] += 1
        time['season'] = 0
    return time

def main():
    while True:
        print("Welcome")
        print("Press enter to begin. ")
        initial_money = 500
        player = {}
        player['Money'] = initial_money
        player['personal'] = 100
        player['environmental'] = 100
        player['social'] = 100
        seasons = ["Summer", "Fall", "Winter", "Spring"]
        # year = 1
        # month = 1
        # season = 0
        time = {"year": 1,
               "month": 1,
               "season": 0}
        #green bar raises
        #description of in-world reason why you got the farm, where it is (american south east, etc.)
        lose = False
        while lose == False:
            print(f"{seasons[time['season']]}, year {time['year']}, month {time['month']}")
            print("Which crops to plant?")
            choice = input("choose a choice")
            print("result of choice")
            pass_time(time)

            #if choice a print a if choice b print b

main()