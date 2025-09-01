import random
import json
with open("build_choices.json", "r") as f:
    build_choices = json.load(f)
with open("All_Killer_Perks.json", "r") as f:
    killer_perks = json.load(f)
with open("killers.json", "r") as f:
    killer_choices = json.load(f)
with open("stealth_perks.json", "r") as f:
    stealth_perks = json.load(f)
with open("slowdown_perks.json", "r") as f:
        slowdown_perks = json.load(f)
with open("obsession_perks.json", "r") as f:
    obsession_perks = json.load(f)
with open("haste_perks.json", "r") as f:
    haste_perks = json.load(f)
with open("gen_perks.json", "r") as f:
    gen_perks = json.load(f)
with open("aura_perks.json", "r") as f:
    aura_perks = json.load(f)
with open("beginner_perks.json", "r") as f:
    beginner_perks = json.load(f)
with open("endgame_perks.json", "r") as f:
    endgame_perks = json.load(f)
with open("antiheal_perks.json", "r") as f:
    antiheal_perks = json.load(f)
with open("hex_perks.json", "r") as f:
    hex_perks = json.load(f)


def get_killer_choice():
    print ("Welcome to the Dead By Daylight killer build generator!")
    print ("We have the following killers available:\n")
    print (killer_choices)
    killer_choice = input("Please select your killer: ")
    while killer_choice in killer_choices:
        print("You have chosen " + killer_choice)
        print("  ")
        break
    else:
        print("Invalid input, please select from the following options:")
        print(f"{killer_choices}\n")
        killer_choice = input("Please select your killer: ")

def get_build_choice():
    print("We have the following build types available:\n")
    print(build_choices)
    print("  ")
    build_choice = input("Please select your build type: ")
    if build_choice in build_choices:
        print(f"You have chosen the {build_choice} build")
        print("  ")
    else:
        print("Invalid input, please select from the following options:")
        print(f"{build_choices}\n")
        build_choice = input("Please select your build: ") # change this to generating for 3 secs
    if build_choice == "stealth":
        stealth_build = random.sample(stealth_perks, k=4)
        print("Here is your stealth build:")
        print(stealth_build)
    elif build_choice == "slowdown":
        slowdown_build = random.sample(slowdown_perks, k=4)
        print("Here is your slowdown build:")
        print(slowdown_build)
    elif build_choice == "obsession based":
        obsession_build = random.sample(obsession_perks, k=4)
        print("Here is your obsession based build:")
        print(obsession_build)
    elif build_choice == "haste":
        haste_build = random.sample(haste_perks, k=4)
        print("Here is your haste build:")
        print(haste_build)
    elif build_choice == "gen kicking":
        gen_build = random.sample(gen_perks, k=4)
        print("Here is your gen kicking build:")
        print(gen_build)
    elif build_choice == "aura reading":
        aura_build = random.sample(aura_perks, k=4)
        print("Here is your aura reading build:")
        print(aura_build)
    elif build_choice == "beginner":
        beginner_build = random.sample(beginner_perks, k=4)
        print("Here is your beginner build:")
        print(beginner_build)
    elif build_choice == "endgame":
        endgame_build = random.sample(endgame_perks, k=4)
        print("Here is your endgame build:")
        print(endgame_build)
    elif build_choice == "anti healing":
        antiheal_build = random.sample(antiheal_perks, k=4)
        print("Here is your anti healing build:")
        print(antiheal_build)
    elif build_choice == "hex":
        hex_build = random.sample(hex_perks, k=4)
        print("Here is your hex build:")
        print(hex_build)
    elif build_choice == "random":
        random_build = random.sample(killer_perks, k=4)
        print("Here is your random build:")
        print(random_build)

get_killer_choice()
get_build_choice()


