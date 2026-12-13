import json
import datetime
import loot_box

try:
    with open("save.json", "r") as file:
        save_data = json.load(file)

except FileNotFoundError:
    save_data = {
        "gold": 0,
        "bag": [],
        "last_opened": ""
    }

gold, item = loot_box.open_box()

save_data["gold"] += gold
save_data["bag"].append(item)

save_data["last_opened"] = datetime.datetime.now().strftime("%Y-%m-%d%H:%M")

with open("save.json", "w") as file:
    json.dump(save_data, file, indent=4)

print("Daily Loot Box Opened!")
print(f"Gold: {save_data['gold']}")
print(f"Bag: {save_data['bag']}")
print(f"Last Opened: {save_data['last_opened']}")
