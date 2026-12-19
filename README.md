# UNO in Python
A terminal version of UNO where you play against the computer. You each start with seven cards. The first to get rid of all their cards wins.
## Run it
You’ll need Python 3. No extra packages are required. From the project folder, run:
python "project02hawkins (1).py"
On Windows, use py "project02hawkins (1).py" if the python command doesn’t work.
## How to play
1. Look at the top card and the active color. Type the number next to a card in your hand to play it, or type d to draw and end your turn.
2. A card is playable if it matches the active color or the top card’s number or action. For example, on a Red 5, you can play a red card, a 5 of any color, or a Wild.
3. Wild lets you choose the next color. Draw Two and Wild Draw Four make your opponent draw cards and miss a turn. In this two-player version, Skip and Reverse both skip your opponent’s turn.
4. The game calls “UNO!” when either player has one card left. Empty your hand before the computer does to win.
## How it works
The game builds and shuffles a 108-card deck. It uses lists for both hands, the draw pile, and the discard pile, and separate functions to check moves, draw cards, and apply action cards. When the draw pile runs out, the game reshuffles the discards while leaving the top card in play.

Built for Computer Programming at Benedictine University, Fall 2026.
