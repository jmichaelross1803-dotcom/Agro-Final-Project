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
        seasons = ["Summer", "Fall", "Spring", "Winter"]
        year = 1
        month = 1
        season = 0
        #green bar raises
        #description of in-world reason why you got the farm, where it is (american south east, etc.)
        lose = False
        while lose == False:
            print(f"{seasons[season]}, year {year}, month {month}")
            print("Which crops to plant?")
            choice = input("choose a choice")
            print("result of choice")
            month +=1
            if month > 3:
                season += 1
                month = 1
            if season > 3:
                year += 1
                season = 0

            #if choice a print a if choice b print b

main()