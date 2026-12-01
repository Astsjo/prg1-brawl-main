import json

def silent_save(coins, player_stats, player_hp, items, dice_count, xp, upgrade_points, name):
    save_data = {
        "coins": coins,
        "player_stats": player_stats,
        "player_hp": player_hp,
        "items": items, 
        "xp": xp,
        "upgrade_points": upgrade_points,
        "name": name,
        "dice_count": dice_count
    }
    with open("save.json", "w", encoding="utf-8") as file:
        json.dump(save_data, file)

def save(coins, player_stats, player_hp, items, dice_count, xp, upgrade_points, name):
    print("Sparar...")
    save_data = {
        "coins": coins,
        "player_stats": player_stats,
        "player_hp": player_hp,
        "items": items, 
        "xp": xp,
        "upgrade_points": upgrade_points,
        "name": name,
        "dice_count": dice_count
    }
    with open("save.json", "w", encoding="utf-8") as file:
        json.dump(save_data, file)
    print("Sparat!")

def load():
    try:
        with open("save.json", "r", encoding="utf-8") as file:
            data = json.load(file)
        return (
            data["coins"],
            data["player_stats"],
            data["player_hp"],
            data["items"],
            data["xp"],
            data["upgrade_points"],
            data["name"],
            data["dice_count"]
        )
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
            print("No save file or data available.")
            return None, None, None, None, None, None, None, None
