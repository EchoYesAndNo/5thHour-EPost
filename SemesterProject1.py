#Name: Echo Post
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time traveling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.

hero_init = (partyDict["Shadowheart"]["Init"]) + random.randint(1, 20)
enemy_init = (enemyDict["Dragon"]["Init"]) + random.randint(1,20)
print("Hero Initiative:", hero_init)
print("Enemy Initiative:", enemy_init)

hero_dmg_sides = 8   # 1d8
hero_dmg_mod = 3
enemy_dmg_sides = 10 # 1d10
enemy_dmg_mod = 4

d201 = random.randint(1, 20)
d202 = random.randint(1, 20)
hero = d201 + (partyDict["Shadowheart"]["AtkMod"])
print("Heros roll:", hero)
enemy = d202 + (enemyDict["Dragon"]["AtkMod"])
print("Enemys roll:", enemy)
ac1 = enemyDict["Dragon"]["AC"]
print("Enemies Armour:", ac1)
ac2 = partyDict["Shadowheart"]["AC"]
print("Heroes armour:", ac2)
damage1 = enemyDict["Dragon"]["Damage"]
damage2 = partyDict["Shadowheart"]["Damage"]
hp1 = enemyDict["Dragon"]["HP"]
hp2 = partyDict["Shadowheart"]["HP"]

hero_goes_first = hero_init >= enemy_init

if hero_init >= enemy_init:
    hero_goes_first = True
    print(f"Shadowheart goes first! ({hero_init} vs {enemy_init})\n")
else:
    hero_goes_first = False
    print(f"Dragon goes first! ({enemy_init} vs {hero_init})\n")

round_num = 1
while hp2 > 0 and hp1 > 0:
    print(f"--- Round {round_num} ---")

    if hero_init >= enemy_init:
        hero_goes_first = True
        print("Hero goes first")
        if d201 == 1:
            print("Shadowheart rolls a natural 1 and misses Dragon!")
        elif d201 == 20 or hero >= ac1:
            dmg = random.randint(1, hero_dmg_sides) + hero_dmg_mod
            if d201 == 20:
                dmg *= 2
                print(f"Shadowheart rolls a natural 20 and deals {dmg} double damage!")
            else:
                print(f"Shadowheart hits Dragon for {dmg} damage!")
            hp1 -= dmg
            print(f"Dragon HP: {max(0, hp1)}")
        else:
            print("Shadowheart misses Dragon!")
        if hp1 <= 0:
            break
        d20 = random.randint(1, 20)
        total_atk = d20 + enemy
        print(f"Dragon rolls a {d20} (Total: {total_atk}) to attack...")

        if d20 == 1:
            print("Dragon rolls a natural 1 and misses Shadowheart!")
        elif d20 == 20 or total_atk >= ac2:
            dmg = random.randint(1, enemy_dmg_sides) + enemy_dmg_mod
            if d20 == 20:
                dmg *= 2
                print(f"Dragon rolls a natural 20 and deals {dmg} double damage!")
            else:
                print(f"Dragon hits Shadowheart for {dmg} damage!")
            hp2 -= dmg
            print(f"Shadowheart HP: {max(0, hp2)}")
        else:
            print("Dragon misses Shadowheart!")

    else:
        # 1. Dragon's Turn
        d20 = random.randint(1, 20)
        total_atk = d20 + enemy
        print(f"Dragon rolls a {d20} (Total: {total_atk}) to attack...")

        if d20 == 1:
            print("Dragon rolls a natural 1 and misses Shadowheart!")
        elif d20 == 20 or total_atk >= ac2:
            dmg = random.randint(1, enemy_dmg_sides) + enemy_dmg_mod
            if d20 == 20:
                dmg *= 2
                print(f"Dragon rolls a natural 20 and deals {dmg} double damage!")
            else:
                print(f"Dragon hits Shadowheart for {dmg} damage!")
            hp2 -= dmg
            print(f"Shadowheart HP: {max(0, hp2)}")
        else:
            print("Dragon misses Shadowheart!")

        if hp2 <= 0:
            break

        d20 = random.randint(1, 20)
        total_atk = d20 + hero
        print(f"Shadowheart rolls a {d20} (Total: {total_atk}) to attack...")

        if d20 == 1:
            print("Shadowheart rolls a natural 1 and misses Dragon!")
        elif d20 == 20 or total_atk >= ac1:
            dmg = random.randint(1, hero_dmg_sides) + hero_dmg_mod
            if d20 == 20:
                dmg *= 2
                print(f"Shadowheart rolls a natural 20 and deals {dmg} double damage!")
            else:
                print(f"Shadowheart hits Dragon for {dmg} damage!")
            hp1 -= dmg
            print(f"Dragon HP: {max(0, hp1)}")
        else:
            print("Shadowheart misses Dragon!")

    round_num += 1
    print()

if hp1 > 0:
    print("\nShadowheart wins the battle!")
else:
    print("\nDragon wins the battle!")
