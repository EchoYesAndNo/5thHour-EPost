#Name: Echo Post
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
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

hero_init = (partyDict["Shadowheart"]["Init"]) + random.randint(1, 20)
enemy_init = (enemyDict["Dragon"]["Init"]) + random.randint(1,20)
print("Hero Initiative:", hero_init)
print("Enemy Initiative:", enemy_init)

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

hero1 = random.randint(1,20) + (partyDict["Shadowheart"]["AtkMod"])
enemy1 = random.randint(1,20) + (enemyDict["Dragon"]["AtkMod"])

new_round = (partyDict["Shadowheart"]["HP"] > 0) and (enemyDict["Dragon"]["HP"] > 0)

if hero_init >= enemy_init:
    hero_goes_first = True
    print("Hero goes first")
else:
    hero_goes_first = False
    print("Enemy goes first")

while (partyDict["Shadowheart"]["HP"] > 0) and (enemyDict["Dragon"]["HP"] > 0):
    print("New Round")

    if hero_goes_first:
        d20 = random.randint(1,20)
        hero_attack = hero1
        print("Hero rolls,",d20, "for total of", hero_attack)

        if d20 == 1:
            print("Hero rolled natural 1, Hero Misses")
        elif d20 == 20:
            damage = (random.randint(1, partyDict["Shadowheart"]["Damage"])) * 2
            enemy_health = enemyDict["Dragon"]["HP"] - damage
            print("Hero rolls natural 20, Critical hit for", damage, "damage!")
        elif hero_attack >= enemyDict["Dragon"]["AC"]:
            damage = random.randint(1, partyDict["Shadowheart"]["Damage"])
            enemy_health = enemyDict["Dragon"]["HP"] - damage
            print("Hero hits for", damage, "damage!")
        else:
            print("Hero misses!")

        d20 = random.randint(1, 20)
        attack_roll = d20 + enemyDict["Dragon"]["AtkMod"]
        print("Enemy rolls a", d20, "for a total attack of", attack_roll)

        if d20 == 1:
            print("Natural 1! Enemy misses!")
        elif d20 == 20:
            damage1 = (random.randint(1, enemyDict["Dragon"]["Damage"])) * 2
            hero_hp = partyDict["Shadowheart"]["HP"] - damage1
            print("Hero rolls natural 20, Critical hit for", damage1, "damage!")
        elif attack_roll >= partyDict["Shadowheart"]["AC"]:
            damage = random.randint(1, enemyDict["Dragon"]["Damage"])
            hero_hp = partyDict["Shadowheart"]["HP"] - damage
            print("Enemy hits for", damage, "damage!")
        else:
            print("Enemy misses!")
            print(hero_hp)
    elif hero_hp <= 0:
        print("Hero is dead! Enemy wins!")

        d20 = random.randint(1, 20)
        attack_roll = d20 + partyDict["Shadowheart"]["AtkMod"]
        print("Hero rolls a", d20, "for a total attack of", attack_roll)
        if d20 == 1:
            print("Natural 1! Hero misses!")
        elif d20 == 20:
            damage = (random.randint(1, partyDict["Shadowheart"]["Damage"])) * 2
            enemy_hp = enemyDict["Dragon"]["HP"] - damage
            print("Natural 20! Critical hit for", damage, "damage!")
        elif attack_roll >= enemyDict["Dragon"]["AC"]:
            damage = random.randint(1, partyDict["Shadowheart"]["Damage"])
            enemy_hp = enemyDict["Dragon"]["HP"] - damage
            print("Hero hits for", damage, "damage!")
        else:
            print("Hero misses!")
            print(enemy_hp)
    elif enemy_hp <= 0:
        print("Enemy Dead, Hero wins")

# 3. If the attack hits, roll damage and subtract it from the target's hit points.








# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.





