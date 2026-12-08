import random
import time
from input_validator_EN import valid_float_input, valid_int_input, valid_int_string_input, valid_alternative_input
import sys
from any_key_continue import press_any_key
from brawl_save import silent_save, save, load

def fight_menu(name, player_hp, enemy_name, enemy_hp):
    print("#"*30)
    print(f"\n{name}'s HP: {player_hp}")
    print(f"\n{enemy_name}'s HP: {enemy_hp}\n")
    print("#"*30)
    print("\n(1) Fight")
    print("(2) Inventory")
    print("(3) Exit game\n")
    print("#"*30, "\n")
    fight_choice = valid_alternative_input("Choose an alternative [1-3]: ", allowed_inputs=range(1, 4))
    return fight_choice

def boss_fight_menu(name, player_hp, boss_name, boss_hp):
    print("#"*30)
    print(f"\n{name}'s HP: {player_hp}")
    print(f"\n{boss_name}'s HP: {boss_hp}\n")
    print("#"*30)
    print("\n(1) Fight")
    print("(2) Inventory")
    print("(3) Exit game\n")
    print("#"*30)
    boss_fight_choice = valid_alternative_input("Choose an alternative [1-3]: ", allowed_inputs=range(1, 4))
    return boss_fight_choice

def main_menu(name, player_hp, player_stats, xp, upgrade_points, coins):
    print("#"*30)
    print(f"\n{name}'s stats:")
    print(f"HP: {player_hp}")
    print(f"Defence: {player_stats['Defence_level']['level']}")
    print(f"Luck: {player_stats['Luck_level']['level']}")
    print(f"Level: {player_stats['Player_level']['level']}")
    print(f"\nExperience: {xp}")
    print(f"Available upgrade points: {upgrade_points}")
    print(f"Coins: {coins}\n")
    print("#"*30)
    print("\n(1) Next fight")
    print("(2) Shop")
    print("(3) Upgrade")
    print("(4) Inventory")
    print("(5) Challenge boss")
    print("(6) Exit game\n")
    print("#"*30)
    main_menu_choice = valid_alternative_input("Choose an alternative [1-6]: ", allowed_inputs=range(1, 7))
    return main_menu_choice

def inventory(items, coins):                            # Definerar funktionen och tar in items med dens värden samt mängden mynt
    print(f"Coins: {coins}")                                # Skriver mängden mynt
    available = []                                          # Ny, tom lista
    for item, count in items.items():                        # Sätter item till namnet och count till värdet av den och upprepar för varje item i items
        if count > 0:                                           # Om värdet på en item är större än noll
            available.append(item)                                  # Lägg till item till listan

    if not available:                                       # Om listan är tom
        print("You don't have any items!")                      # Skriv ut att användaren har inga items
        press_any_key()                                         # Vänta tills användaren trycker någonting
        return None                                             # Returnera inget (avslutar funktionen)
    
    for count, name in enumerate(available, start=1):       # Count sätts till numret enumerate tillger och name blir itemname (från listan)
#                                                             startar från 1 och upprepar för varje item i listan
        print(f"({count}) {name}: {items[name]}")               # Skriver ut alternativen (t.ex.: (1) Health Potion: 2)

    allowed = list(range(1, len(available) + 1)) + ["e"]    # Skapar en lista med de tillåtna alternativen att välja mellan
    inventory_choice = valid_alternative_input(
        f"Choose an alternative [1-{len(available)}] or [e] to exit: "
        , allowed)                                          # Ber användaren av sitt val bland de tillgängliga alternativen

    if inventory_choice == "e":                             # Om användaren väljer att avsluta
        return None                                             # Returnera inget (avsluta)

    chosen_item = available[inventory_choice - 1]           # Sätter valet till en item i listan
    return chosen_item                                      # Returnar användarens val

def roll_shop(store_items):
    available = []
    for name, values in store_items.items():
        if values["chance"] > random.random():
            available.append(name)
    return available

def shop(store_items, available, coins):
    while True:
        print("#"*30, "\n")
        if not available:
            print("Nothing is available for sale right now.")
            press_any_key()
            return None, coins

        for number, name in enumerate(available, start=1):
            print(f"({number}) {name}: {store_items[name]['price']}")

        allowed = list(range(1, len(available) + 1)) + ["e"]
        shop_choice = valid_alternative_input(f"\nChoose an alternative [1-{len(available)}] or [e] to exit: ", allowed)
        if shop_choice == "e":
            return None, coins
        if ((coins - (store_items[available[shop_choice-1]]["price"])) >= 0):
            if available[shop_choice-1] == "die":
                if dice_count < 3:
                    coins -= store_items[available[shop_choice-1]]["price"]
                    print(f"You now have 1 more {available[shop_choice-1]}.")
                    purchase = available[shop_choice-1]
                    if store_items[available[shop_choice-1]]['chance'] < random.random():
                        available.remove(available[shop_choice-1])
                    press_any_key()
                    return purchase, coins
                else:
                    print("\nYou already have the maxinum amount of dice!\n")
            else:
                coins -= store_items[available[shop_choice-1]]["price"]
                print(f"You now have 1 more {available[shop_choice-1]}.")
                purchase = available[shop_choice-1]
                if store_items[available[shop_choice-1]]['chance'] < random.random():
                    available.remove(available[shop_choice-1])

                press_any_key()
                return purchase, coins
        else:
            print("\nYou don't have enough money for that!")

def upgrade_menu(upgrade_points, player_xp, player_stats):
    available = []
    first_pass = True
    while True:
        if upgrade_points <= 0:
            print("#"*30)
            print(f"\nYou don't have any upgrade points right now.")
            print(f"You have {player_xp}/1000 xp.\n")
            print("#"*30)
            press_any_key()
            return upgrade_points, None
        else:
            print("#"*30)
            print("\nCurrent stats:")
            print(f"Damage level: {player_stats['Damage_level']['level']}")
            print(f"Luck level: {player_stats['Luck_level']['level']}")
            print(f"Defence level: {player_stats['Defence_level']['level']}\n")
            if first_pass:
                for upgrade in player_stats:
                    if upgrade == "Player_level":
                        pass
                    else:
                        available.append(upgrade)
                first_pass = False
            for number, upgrade in enumerate(available, start=1):
                if upgrade == "Luck_level":
                    print(f"({number}) {upgrade}: {player_stats[upgrade]['level']} point(s)")
                else:
                    print(f"({number}) {upgrade}: 1 point")
            allowed = list(range(1, len(available) + 1)) + ['e']
            upgrade_choice = valid_alternative_input(f"Choose an alternative [1-{len(available)}] or [e] to exit: ", allowed)
            if upgrade_choice == "e":
                return upgrade_points, None
            if available[upgrade_choice-1] == "Luck_level":
                if (upgrade_points - (player_stats['Luck_level']['level'])) >= 0:
                    if player_stats['Luck_level']['level'] < player_stats['Luck_level']['max_level']:
                        upgrade_points -= (player_stats['Luck_level']['level'])
                        return upgrade_points, available[upgrade_choice-1]
                    else:
                        print("You've already achieved max level!")
                else:
                    print("You don't have enough points for that!")
            else:
                upgrade_points -= 1
                return upgrade_points, available[upgrade_choice-1]

def player_damage(player_stats, dice_count, item_bonus):
    luck = player_stats['Luck_level']['level']
    damage_level = player_stats['Damage_level']['level']
    if dice_count == 1:
        damage = random.randint(luck, 6)
    elif dice_count == 2:
        damage = random.randint(luck, 12)
    elif dice_count == 3:
        damage = random.randint(luck, 18)
    damage *= damage_level
    damage *= (item_bonus)
    return damage

def enemy_damage(enemy_level_bonus, enemy_max_damage, player_defence_level):
    damage = random.randint(1, enemy_max_damage)
    damage *= int((enemy_level_bonus/3))
    damage /= player_defence_level
    return damage

def hp_calculation(enemy_hp, boss_hp, player_level):
    enemy_hp += (player_level-1)*(random.randint(20, 50))
    boss_hp  += (player_level-1)*100
    return enemy_hp, boss_hp

def grammar_tutorial():
    print()
    print("#" * 50, "\n")

    print("In yes/no options (shown as [y/n]) one of the options")
    print("is enough. Usually one letter will be capitalized;")
    print("that is the default option if you don't choose one of")
    print("the options.\n")

    print("For choices between preset things, like a list,")
    print("you only need to type the number that goes with that option.\n")

    print("Choices will always be inside square brackets. It can be ")
    print("a range (such as [1-3]), a letter (like [e]), etc\n")

    print("If you give an answer that doesn't work you will be asked to")
    print("choose one of the options. \n")

    print("#" * 50)
    press_any_key()
    print()

def game_tutorial():
    print("\n", "#"*50, "\n")

    print("You'll meet different enemies that you can fight.")
    print("Your goal is to not die and earn as many upgrades/items")
    print("to later go and fight the boss to win the game.\n")

    print("Defeating an enemy will drop coins, experience (xp), and")
    print("potentially an item.\n") 

    print("Earning enough experience will give you an upgrade point")
    print("that you can spend to upgrade a stat.\n")

    print("Between fights you can visit the shop where you can spend")
    print("the coins you earn on items.\n")

    print("Both during and between fights you can open the inventory")
    print("to use items you may have.\n")

    print("#"*50, "\n")
    press_any_key()
    print()


restart = True
enemies = ["Zombie", "Goblin", "Troll", "Ork", "Vampire", "Slime"]
bosses = ["Dragon", "Arch Wizard", "Cylops"]
enemy = random.choice(enemies)

# Main game
while restart:
    load_choice = input("Do you wish to load your latest save [Y/n]: ").lower().strip()
    if load_choice != "n":
        coins, player_stats, player_hp, items, player_xp, upgrade_points, name, dice_count = load()
        if coins == None:
            first_time = True
            name = input("What's your name: ")
            player_hp = 100
            enemy_hp = 100
            items = {
                "health_potion": 0,
                "wet_stone": 0,
                "magic_shield": 0
                }
            item_list = [
                "health_potion",
                "wet_stone",
                "magic_shield",
                ]
            store_items = {
                "health_potion": {"chance": 1.0, "price": 10},
                "wet_stone": {"chance": 0.7, "price": 20},
                "magic_shield": {"chance": 0.4, "price": 35},
                "die": {"chance": 0.3, "price": 50}
            }
            player_stats = {
                "Luck_level": {"level": 1, "max_level": 4},
                "Defence_level": {"level": 1, "max_level": None},
                "Damage_level": {"level": 1, "max_level": None},
                "Player_level": {"level": 1, "max_level": None}
            }

            player_level = 0
            enemy_max_damage = 5
            enemy_level_bonus = 0
            dice_count = 1
            item_bonus = 1
            coins = 0
            player_xp = 0
            upgrade_points = 0
            rounds = 0
            enemy_alive = True
            player_alive = True
            boss_hp = 1000
            boss_alive = True
            magic_shield = False
        else:
            first_time = False
    else:
        first_time = True
        name = input("What's your name: ")
        player_hp = 100
        enemy_hp = 100
        items = {
            "health_potion": 0,
            "wet_stone": 0,
            "magic_shield": 0
            }
        item_list = [
            "health_potion",
            "wet_stone",
            "magic_shield",
            ]
        store_items = {
            "health_potion": {"chance": 1.0, "price": 10},
            "wet_stone": {"chance": 0.7, "price": 20},
            "magic_shield": {"chance": 0.4, "price": 35},
            "die": {"chance": 0.3, "price": 50}
        }
        player_stats = {
            "Luck_level": {"level": 1, "max_level": 4},
            "Defence_level": {"level": 1, "max_level": None},
            "Damage_level": {"level": 1, "max_level": None},
            "Player_level": {"level": 1, "max_level": None}
        }

        player_level = 0
        enemy_max_damage = 5
        enemy_level_bonus = 0
        dice_count = 1
        item_bonus = 1
        coins = 0
        player_xp = 0
        upgrade_points = 0
        rounds = 0
        enemy_alive = True
        player_alive = True
        boss_hp = 1000
        boss_alive = True
        magic_shield = False

    while player_hp > 0:
        if first_time:
            print("\nWelcome!")
            tutorial_grammar = input("Would you like a tutorial for the controls? [Y/n]: ").lower().strip()
            if tutorial_grammar != "n":
                grammar_tutorial()
            tutorial_game = input("Would you like a tutorial for how the game will work? [Y/n]: ").lower().strip()
            if tutorial_game != "n":
                game_tutorial()
            first_time = False
            while player_alive and enemy_alive:
                first_time = False
                choice = fight_menu(name, player_hp, enemy, enemy_hp)
                enemy_alive = True
                if choice == 1:
                    enemy_hp -= player_damage(player_stats, dice_count, item_bonus)
                    if enemy_hp > 0:
                        player_hp -= enemy_damage(player_stats['Player_level']['level'], enemy_max_damage, player_stats['Defence_level']['level'])
                    else:
                        pass
                elif choice == 2:
                    item_choice = inventory(items, coins)
                elif choice == 3:
                    sys.exit()
                if player_hp <= 0:
                    player_alive = False
                    break
                if enemy_hp <= 0:
                    enemy_alive = False
                    break
            first_time = False
            if player_alive and not enemy_alive:
                rnd_num = random.randint(1, (1+player_stats['Luck_level']['level']))
                if rnd_num >= 2:
                    item_dropped = random.choice(item_list)
                else:
                    item_dropped = None
                rnd_xp = random.randint(50, (175*player_stats['Luck_level']['level']))
                rnd_coin_drop = random.randint(10, (20*player_stats['Luck_level']['level'])) 
                print(f"\nYou defeated {enemy}!")
                print(f"It dropped: ")
                print(f"{rnd_xp} xp")
                print(f"{rnd_coin_drop} coins")
                if rnd_num >= 2:
                    print(f"1 {item_dropped}\n")
                player_xp += rnd_xp
                coins += rnd_coin_drop
                if item_dropped == "health_potion":
                    items["health_potion"] += 1
                elif item_dropped == "wet_stone":
                    items["wet_stone"] += 1
                elif item_dropped == "magic_shield":
                    items["magic_shield"] += 1
                if player_xp >= 1000:
                    upgrade_points += 1
                    player_xp -= 1000
                player_hp += 40
                rounds += 1
                available = roll_shop(store_items)
                item_bonus = 1
                silent_save(coins, player_stats, player_hp, items, player_xp, upgrade_points, name, dice_count)
            elif player_hp < 0: 
                player_alive = False
                print("You died and lost!")
                silent_save(None, None, None, None, None, None, None, None)
                break
        choice = main_menu(name, player_hp, player_stats, player_xp, upgrade_points, coins)
        if choice == 1:
            enemy = random.choice(enemies)
            enemy_alive = True
            enemy_hp = 100
            enemy_hp, boss_hp = hp_calculation(enemy_hp, boss_hp, player_stats['Player_level']['level'])
            while player_alive and enemy_alive:
                choice = fight_menu(name, player_hp, enemy, enemy_hp)
                enemy_alive = True
                if choice == 1:
                    enemy_hp -= player_damage(player_stats, dice_count, item_bonus)
                    if enemy_hp > 0:
                        if not magic_shield:
                            player_hp -= enemy_damage(player_stats['Player_level']['level'], enemy_max_damage, player_stats['Defence_level']['level'])
                        else:
                            print(f"The enemies attack got blocked by {name}'s magic shield!")
                            magic_shield = False
                    else:
                        pass
                elif choice == 2:
                    item_choice = inventory(items, coins)
                    if item_choice == "health_potion":
                        player_hp += 50
                        items["health_potion"] -= 1
                        print("\n50 HP recovered.\n")
                    elif item_choice == "wet_stone":
                        item_bonus = 2
                        items["wet_stone"] -= 1
                        print("\nYour blade has been sharpened (2x damage for next battle)\n")
                    elif item_choice == "magic_shield":
                        magic_shield = True
                        items["magic_shield"] -= 1
                        print(f"\n{name} summons a magical shield around themselves!\n")
                elif choice == 3:
                    save(coins, player_stats, player_hp, items, dice_count, player_xp, upgrade_points, name)
                    sys.exit()
                if player_hp <= 0:
                    player_alive = False
                    break
                if enemy_hp <= 0:
                    enemy_alive = False
                    break
            if player_alive and not enemy_alive:
                enemy_alive = False
                rnd_num = random.randint(1, (1+player_stats['Luck_level']['level']))
                if rnd_num >= 2:
                    item_dropped = random.choice(item_list)
                rnd_xp = random.randint(50, (175*player_stats['Luck_level']['level']))
                rnd_coin_drop = random.randint(10, (20*player_stats['Luck_level']['level'])) 
                print(f"\nYou defeated {enemy}!")
                print("It dropped: ")
                print(f"{rnd_xp} xp")
                print(f"{rnd_coin_drop} coins")
                if rnd_num == 2:
                    print(f"1 {item_dropped}\n")
                player_xp += rnd_xp
                coins += rnd_coin_drop
                if player_xp >= 1000:
                    upgrade_points += 1
                    player_stats['Player_level']['level'] += 1
                    player_xp -= 1000
                player_hp += 50
                rounds += 1
                available = roll_shop(store_items)
                item_bonus = 1
                silent_save(coins, player_stats, player_hp, items, player_xp, upgrade_points, name, dice_count)
            elif not player_alive:
                player_alive = False
                print("You died and lost!")
                silent_save(None, None, None, None, None, None, None, None)
                break
        elif choice == 2:
            purchase, coins = shop(store_items, available, coins)
            if not purchase == None:
                if purchase == "die":
                    dice_count += 1
                else:
                    items[purchase] += 1
        elif choice == 3:
            upgrade_points, upgrade_choice = upgrade_menu(upgrade_points, player_xp, player_stats)
            if not upgrade_choice == None:
                player_stats[upgrade_choice]["level"] += 1
        elif choice == 4:
            item_choice = inventory(items, coins)
            if item_choice == "health_potion":
                player_hp += 50
                items["health_potion"] -= 1
                print("\n50 HP recovered.\n")
            elif item_choice == "wet_stone":
                item_bonus = 2
                items["wet_stone"] -= 1
                print("\nYour blade has been sharpened! (2x damage for next battle)\n")
            elif item_choice == "magic_shield":
                magic_shield = True
                items["magic_shield"] -= 1
                print(f"\n{name} summons a magical shield around themselves!\n")

        elif choice == 5:
            boss = random.choice(bosses)
            while player_alive and boss_alive:
                boss_fight_choice = boss_fight_menu(name, player_hp, boss, boss_hp)
                if boss_fight_choice == 1:
                    boss_hp -= player_damage(player_stats, dice_count, item_bonus)
                    if boss_hp > 0:
                        if not magic_shield:
                            player_hp -= enemy_damage(player_stats['Player_level']['level'], enemy_max_damage, player_stats['Defence_level']['level'])
                        else:
                            print(f"The enemie's attack got blocked by {name}'s magic shield!")
                            magic_shield = False
                    else:
                        pass
                elif boss_fight_choice == 2:
                    item_choice = inventory(items, coins)
                    if item_choice == "health_potion":
                        player_hp += 50
                        items["health_potion"] -= 1
                        print("\n50 HP recovered.\n")
                    elif item_choice == "wet_stone":
                        item_bonus = 2
                        items["wet_stone"] -= 1
                        print("\nYour blade has been sharpened (2x damage for next battle)\n")
                    elif item_choice == "magic_shield":
                        magic_shield = True
                        items["magic_shield"] -= 1
                        print(f"\n{name} summons a magical shield around themselves!\n")
                        magic_shield = True
                elif boss_fight_choice == 3:
                    save(coins, player_stats, player_hp, items, dice_count, player_xp, upgrade_points, name)
                    sys.exit()
                if player_hp <= 0:
                    player_alive = False
                    break
                if boss_hp <= 0:
                    boss_alive = False
                    break
            if player_alive and not boss_alive:
                print("#"*50)
                print(f"\n\n Congrats!")
                print(f"\n {name} has slain the final boss and won their adventure!")
                print(f"\n You finished with:")
                print(f"{coins} coins")
                print(f"{player_xp} experience")
                print(f"{player_stats['Player_level']['level']} levels")
                print(f"{items['health_potion']} health potions, {items['wet_stone']} wet_stone, {items['magic_shield']} item 3\n")
                print("#"*50)
                press_any_key()
                sys.exit()
            elif not player_alive:
                player_alive = False
                print("You died and lost!")
                break
        elif choice == 6:
            save(coins, player_stats, player_hp, items, dice_count, player_xp, upgrade_points, name)
            sys.exit()
    break