windSpeed =  float(input("What is wind speed today:"))
weather = input("weather is good or bad:")
badminton = "go to play" if windSpeed <= 10 and weather == "good" else "stay home"
print(badminton)