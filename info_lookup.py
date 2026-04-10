import json
try:
    with open("info.json", "r") as file: # Try's to open info.json file
        data = json.load(file)
except FileNotFoundError: # Only runs if file does not exist
    with open("info.json", "w") as file: # This creates the file
        json.dump({}, file) # puts {} in the file that makes it a Dict
    data = {}

start = input("Would you like to start? (y/n): ")

if start == "y":
    while True:
        # MAIN MENU
        print("======================")
        print("Welcome to Info Tracker")
        print("======================")
        print("1.) Add")
        print("2.) Remove")
        print("3.) View")
        print("4.) About")
        print("5.) End")

        menu = input("What would you like to do: ").title().strip()
        if menu == "Add":
            # ADD MENU
            while True:
                name = input("What is the person's name? (or press ENTER to go back): ")
               
                # Goes back to Main Menu
                if name == "":
                    break
                
                info_key = input("What kind of info would you like to save?: ") # The type of info the user is adding
                info_value = input(f"What is {name}'s {info_key}?: ") # the actuall info user is adding
                # Checks if name is in data if not it creates a dict section for it
                if name not in data: 
                    data[name] = {}
                
                data[name][info_key] = info_value # # Opens Dict, Opens "Name" Section then adds the info key then sets the info value

                with open("info.json", "w") as file: # this opens the info.json file in write mode
                    json.dump(data, file, indent=4) # Takes info from data dict then saves it to file(info.json) then makes it look pretty with indent=4
        
        if menu == "Remove":
            # REMOVE MENU
            while True:
                name = input("Who would you like to remove (or press ENTER to go back): ")

                if name == "":
                    break

                if name in data:
                    del data[name]
                    print(f"{name} has be removed.")
                else:
                    print("Person not found.")
                
                with open("info.json", "w") as file:
                    json.dump(data, file, indent=4)

        if menu == "View":
            # VIEW MENU
            while True:
                name = input("Who do you want to view? (or press ENTER to go back): ")

                if name in data:
                    print(f"\n{name}:")
                    for key, value in data[name].items():
                        print(f"  {key}: {value}")
                else:
                    print("Person not Found.")

        if menu == "About":
            while True:
                print("Created By: Alex Raszkowski\nDate Created: 4/9/2026\nCheck out my github at: https://github.com/AlexRaszkowski")
                choice = input("press ENTER to go back:").title().strip()
                if choice == "":
                    break
        if menu == "End":
            break
                
            
                