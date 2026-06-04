import json
def save_inventory(devices, filename="data/known_devices.json"):
    with open(filename, "w") as file:
        json.dump(devices, file, indent=4)

def load_inventory(filename="data/known_devices.json"):
    try:
        with open(filename, "r") as files:
            return json.load(files)

    except (FileNotFoundError, json.JSONDecodeError):
        return []