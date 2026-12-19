import random

title = "WELCOME: Uno, Dos, Tres..... UNO!"
print(title)

colors = ["Red", "Yellow", "Green", "Blue"]
values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, "Skip", "Reverse", "Draw Two"]
wilds = ["Wild", "Wild Draw Four"]

#Function 1: Build and shuffle the 108-card deck
def build_deck():
    new_deck = []
    for color in colors:
        for value in values:
            card = f"{color} {value}"
            new_deck.append(card)
            if value != 0:
                new_deck.append(card)
    for i in range(4):
        for wild in wilds:
            new_deck.append(wild)
    random.shuffle(new_deck)
    return new_deck


#Function 2: Safely draw cards and reshuffle discard pile if deck is empty
def draw_card(deck, discard_pile, hand, count=1):
    for _ in range(count):
        if not deck:
            top = discard_pile.pop()
            deck.extend(discard_pile)
            discard_pile.clear()
            discard_pile.append(top)
            random.shuffle(deck)
            print("Deck reshuffled!")
        if deck:
            hand.append(deck.pop())


#Function 3: Check if a card can legally be played
def can_play(card, top_card, current_color):
    if "Wild" in card:
        return True
    card_color, card_value = card.split(" ", 1)
    top_value = top_card.split(" ", 1)[1] if " " in top_card else ""
    return card_color == current_color or card_value == top_value


#Function 4: Play a card, pick Wild colors, and apply action card penalties
def play_card(hand, opponent_hand, card, deck, discard_pile, is_player=True):
    hand.remove(card)
    discard_pile.append(card)

    #Determine new active color
    if "Wild" in card:
        if is_player:
            new_color = input("Pick color (Red/Yellow/Green/Blue): ").capitalize()
            while new_color not in colors:
                new_color = input("Invalid color. Pick Red, Yellow, Green, or Blue: ").capitalize()
        else:
            new_color = random.choice(colors)
            print(f"Computer chose {new_color}!")
    else:
        new_color = card.split(" ", 1)[0]

    #Check for action card effects (returns True if opponent loses their turn)
    skip_opponent = False
    if "Draw Two" in card:
        draw_card(deck, discard_pile, opponent_hand, 2)
        print("Opponent draws 2 cards and loses their turn!")
        skip_opponent = True
    elif "Wild Draw Four" in card:
        draw_card(deck, discard_pile, opponent_hand, 4)
        print("Opponent draws 4 cards and loses their turn!")
        skip_opponent = True
    elif "Skip" in card or "Reverse" in card:
        print("Opponent's turn is skipped!")
        skip_opponent = True

    return new_color, skip_opponent


#setup loop
deck = build_deck()
player_hand = []
computer_hand = []

draw_card(deck, [], player_hand, 7)
draw_card(deck, [], computer_hand, 7)

discard_pile = [deck.pop()]
current_color = discard_pile[-1].split(" ", 1)[0]
if current_color == "Wild":
    current_color = random.choice(colors)

turn = "player"

#main game loop
while player_hand and computer_hand:
    top_card = discard_pile[-1]
    print(f"\nTop card: {top_card} | Active color: {current_color}")

    if turn == "player":
        print(f"Computer has {len(computer_hand)} cards left.")
        for i, card in enumerate(player_hand):
            print(f"{i}: {card}")

        choice = input("Pick a card number (or 'd' to draw): ")

        if choice.lower() == "d":
            draw_card(deck, discard_pile, player_hand, 1)
            print(f"You drew: {player_hand[-1]}")
            turn = "computer"
        elif choice.isdigit() and 0 <= int(choice) < len(player_hand):
            selected = player_hand[int(choice)]
            if can_play(selected, top_card, current_color):
                current_color, skip = play_card(
                    player_hand, computer_hand, selected, deck, discard_pile, is_player=True
                )
                if len(player_hand) == 1:
                    print("UNO!")
                if not skip:
                    turn = "computer"
            else:
                print("You can't play that card! Try again.")
        else:
            print("Invalid input! Try again.")

    else:
        playable = [c for c in computer_hand if can_play(c, top_card, current_color)]
        if playable:
            chosen = random.choice(playable)
            print(f"Computer played: {chosen}")
            current_color, skip = play_card(
                computer_hand, player_hand, chosen, deck, discard_pile, is_player=False
            )
            if len(computer_hand) == 1:
                print("Computer yells UNO!")
            if not skip:
                turn = "player"
        else:
            draw_card(deck, discard_pile, computer_hand, 1)
            print("Computer drew a card.")
            turn = "player"

#GAME OVER
if not player_hand:
    print("\nUNO! You win!")
else:
    print("\nComputer wins!")