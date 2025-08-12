# An app to help you get to whichever score you seek to achieve on www.brilliant.org's weekly competitions:

# Greet the user:

print ("Welcome to the app!")

# Get user's name:

user_name = input ("What is your name?\n")
print (f"Nice to meet you, {user_name.title()}")

# Ask the user for how many hours are left in the competition:

hours = int ( input ("How many hours are left in the competition?\n"))

# Ask the user for their current score:

current_score = int (input ("What is your current score?\n"))

# Ask the user for the score they would like to attain: 

desired_score = int (input ("What is the score you wish to achieve?\n"))

# Calculate how many points the user needs in order to catch up to 3rd place: 

points_needed = desired_score - current_score

# As long as the user has not earned the points they need to win, the program will keep running:

while points_needed > 0:
    
    # The hourly score will determine how many points the user needs to earn at minimum per hour:

    hourly_score = points_needed // hours

    # Inform the user of how many hourly points they'll need, what hour they are on, and the remaining points needed:
    
    if hourly_score > 0:
        if hourly_score == 1:
            print(f"You need {hourly_score} more point for this hour. It is hour {hours}, and you need {points_needed} more point overall.")
        else:
            print (f"\n\tYou need {hourly_score} points for this hour. It is hour {hours}, and you need {points_needed} more points overall.") 

    # As long as the hourly score hasn't reached 0, the user is still working on the hour:

    while hourly_score > 0:
        points_earned = int ( input (f"\nHow many points did you earn so far?\n"))
        hourly_score -= points_earned
        points_needed -= points_earned
        if hourly_score > 0:
            if hourly_score == 1:
                print (f"\nYou need {hourly_score} more point for this hour. Keep going!")
            else:
                print (f"\nYou need {hourly_score} more points for this hour. Keep going!")

    # The completion of the while loop above means that the user has earned enough points for the hour. One less hour:

    print (f"\nGreat work, you have completed hour {hours}!")

    hours -= 1
    
    print("---------------------------------------------")

# If the user has achieved their desired score, the program exits with a congratulations:

print (f"\nCongratulations, {user_name}!")
print ('''                                              :. ,..
                                            .' :~.':_.,
                                          .'   ::.::'.'
                                         :     ::'  .:
                                       `.:    .:  .:/
                                        `::--.:'.::'
                                          |. _:===-'
                                         / /
                        ,---.---.    __,','
                       (~`.  \   )   )','.,---..
                        `v`\ | ,' .-'.:,'_____   `.
                            )|/.-~.--~~--.   ~~~-. \\
                          _/-'_.-~        ""---.._`.|
                     _.-~~_.-~                    ""'
              _..--~~_.(~~
   __...---~~~_..--~~
,'___...---~~~
''')
