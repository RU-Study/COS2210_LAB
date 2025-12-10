def split_deck(deck):
    center = int(len(deck) / 2)
    
    return [deck[:center], deck[center:]]


deck = input("Please enter the card in the deck (separated  by space): ")
commandList = input("Please enter the command (e.g., CSCS): ")

deck = deck.split()

for command in commandList:
    match command.upper():
        case "C":
            new_deck = split_deck(deck)
            deck = new_deck[1]
            deck.extend(new_deck[0])
        
        case  "S":
            new_deck = split_deck(deck)
            deck = []
            
            for index, value in enumerate(new_deck[0]):
                deck.extend([value, new_deck[1][index]])
            

print("The final stage of the deck is: ", end="")

for item in deck:
    print(item.upper(), end=" ")