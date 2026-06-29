wind_speed = int(input("what is today wind_speed in km:"))
weather = input("Is today rain (Y/N):")
if wind_speed >=10 or weather == "Y":
    print("睡觉长蘑菇")
elif wind_speed <10:
    print("you can play badminton today")