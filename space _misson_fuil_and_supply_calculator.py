distance = int(await input("what distance is for the Nasa space misson: "))
def calculate_fuel(distance):
    return (distance * 500)

total_fuel = calculate_fuel(distance)
print("the fuel that the rocket will need ", total_fuel , "gallons")


astornots = int(await input("astornots are there?: "))
days = int(await input("how many days are there?: "))
def calculate_food(astornots,days):
    return (astornots * days * 3)
caculator_food = calculate_food(astornots,days)
print(caculator_food, "total meals needed for ", astornots , "astornots for" , days , "days")

def show():
    if total_fuel >= 100000:
        print("too much distance,the rocket has 100000 capacity or I will kick you off a clif and fire you")
    else:
        print("you are good to fly")
    print(caculator_food, "total meals needed for ", astornots , "astornots for" , days , "days")
    print("the fuel that the rocket will need ", total_fuel , "gallons")
    print("ready for take off")
    print("3")
    print("2")
    print("1")
    print("blast off and never come back")
    print("they will go to Juiper")
snow = show()
print(snow)
