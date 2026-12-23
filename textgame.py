def play_game():
    # rooms descriptions, items, and exits
    rooms = {
        "the gambit": {
            "description": "its a rather shabby place you'd want to get out of, wouldn't you? well theres a door that leads to a big room",
            "exits": {"door": "big room"},  
            "item": None
        },
        "big room": {
            "description": "as said, it is a very big room. there are 3 doors to the north, west and east",
            "exits": {
                "north": "diddy's party",
                "west": "discord mod room",
                "east": "outside"
            },   
            "item": "ancient key that looks pretty important"
        },
        "diddy's party": {
            "description": "oh hell no get out of here now before you get oiled up wait is that sachin?",
            "exits": {"south": "big room"},
            "item": None 
        },
        "discord mod room": {
            "description": "HOLY FUCK IT SMELLS LIKE SHIT IN HERE GET OUT BEFORE YOU DIE",
            "exits": {"east": "big room"},
            "item": None
        },
        "outside": {
            "description": "you found sunlight and fresh air good job ace! now go touch grass and get a job you bum",
            "exits": {"west": "big room"},
            "item": None 
        }
    }
    
    current_room = "the gambit"  
    inventory = []

    print("GAMBLERS GAMBIT: Punishment for buying a 10k gamma doppler butterfly knife in CS2 and 50 titan holos.")
    print("Commands: go [direction], get [item], inventory, quit\n")
    
    # the real game boyos
    while True:
        room_data = rooms[current_room]
        print(f"\nLocation: {current_room}")
        print(room_data["description"])
        
        if room_data["item"]:
            print(f"you see a {room_data['item']}.")
        if current_room=="the gambit":
            print("you really can only type 'go door', 'go to door', 'go big room'")
            
        if current_room == "big room":
            print("you can type 'get key' to grab the key, or 'go north', 'go west', or 'go east'.")
            
        
        if current_room == "outside":
            break
            
        if current_room == "diddy's party":
            print("\nGAME OVER: its too late you were terriblly diddled until you passed out. when you woke up this continued and then you died")
            break
            
        if current_room == "discord mod room":
            print("\nGAME OVER: it smelled so bad you were gonna die an agonizing death, but the mod put you out of your misery and buried you under his weight, crushing you instantly")
            break  
            
        # inputs
        command = input("\n> ").strip().lower().split()
        if not command:
            continue
        action = command[0]
        
        if action == "quit":
            print("stinky quitter")
            exit()
            
        elif action == "inventory":
            print("if you didnt spend so much money on cs2 skins it would be a bit fuller:", ", ".join(inventory) if inventory else "Empty")
            
        elif (action == "go" and len(command) > 1) or action in room_data["exits"]:
            # Supports 'go door', 'go to door', or just 'door'
            if action == "go":
                direction = command[2] if (len(command) > 2 and command[1] == "to") else command[1]
            else:
                direction = action
                
            if direction in room_data["exits"]:
                next_room = room_data["exits"][direction]
                valid_rooms = ["diddy's party", "discord mod room", "outside"]
                if next_room in valid_rooms and "ancient key that looks pretty important" not in inventory:
                    print("bozo you open a door with keys go grab one")
                else:
                    current_room = next_room
            else:
                print("you can't go that way dumbass")
                
        elif action == "get" and len(command) > 1:
            item_name = " ".join(command[1:])
            if room_data["item"] and item_name in room_data["item"]:
                actual_item = room_data["item"]
                inventory.append(actual_item)
                room_data["item"] = None
                print(f"You picked up the {actual_item}.")
            else:
                print("bro is schizophrenic")
                
        else:
            print("those aren't valid inputs buster")

if __name__ == "__main__":
    while True:
        play_game()
        while True:
            replay=input("\nwould you like to run it back? (y/n): ").strip().lower()
            if replay in ["y", "yes"]:
                print("\n fuckin dumbass whatever")
                break
            elif replay in ["n","no"]:
                print("hey you are actually smart")
                exit()
            else:
                print("ok im taking that as a yes bitch")
                break
