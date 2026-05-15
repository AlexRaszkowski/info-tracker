import json

def save_json(data, filename):
    if not filename.lower().endswith(".json"):
        filename += ".json"

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_json(filename):
    if not filename.lower().endswith(".json"):
        filename += ".json"

    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}