total_rocket_fuel_capacity = 100000

distance = int(await input("what distance (in million mile) is for the NASA space misson travelling? : "))
def calculate_fuel(distance):
    return (distance * 500)

total_fuel = calculate_fuel(distance)
#print("the fuel that the rocket will need ", total_fuel , "gallons")


astronauts = int(await input("How many astornauts are there?: "))
days = int(await input("How many days are there?: "))
def calculate_food(astronauts,days):
    return (astronauts * days * 3)
caculator_food = calculate_food(astronauts,days)
#print(caculator_food, "total meals needed for ", astronauts , "astornots for" , days , "days\n")

def show():
    if total_fuel >= total_rocket_fuel_capacity:
        print("too much distance,the rocket has 100000 capacity or I will kick you off a clif and fire you")
        print(caculator_food, "total meals needed for ", astronauts , "astornots for" , days , "days")
        print("the fuel that the rocket will need ", total_fuel , "gallons")
    else:
        print("you are good to fly")
        print(caculator_food, "total meals needed for ", astronauts , "astornots for" , days , "days")
        print("the fuel that the rocket will need ", total_fuel , "gallons")
        print("ready for take off")
        print("3")
        print("2")
        print("1")
        print("blast off and never come back")
        print("they will go to Jupiter")
        print("\n")
show()
