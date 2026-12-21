# Python Blackjack Game

## Project Overview

A command-line Blackjack game developed using Python, where a player competes against the computer. The objective is to achieve a score as close to 21 as possible without exceeding it.

The project demonstrates Python fundamentals through random card generation, list manipulation, conditional statements, loops and automated computer decision-making.

## Features

- Interactive command-line gameplay.
- Random card generation for the player and computer.
- Automatic score calculation.
- Option to draw additional cards or pass.
- Automated computer card selection until its score reaches at least 17.
- Dynamic Ace value adjustment from 11 to 1.
- Win, loss and draw detection.
- Display of player and computer cards and final scores.

## Technologies Used

- Python 3
- Random module
- Visual Studio Code

## Project Structure

```text
Python-Blackjack-Game/
├── Black Jack List.py
└── README.md
```

## Python Concepts Used

- Lists
- Random module
- For loops
- While loops
- Nested conditional statements
- Logical operators
- List indexing
- List manipulation
- append() method
- index() method
- sum() function
- range() function
- User input
- Formatted strings (f-strings)

## Game Rules

1. The player and computer initially receive two random cards.
2. The player can view their cards and the computer's first card.
3. The player can draw additional cards or pass.
4. The computer draws cards while its score is below 17.
5. An Ace can have a value of 11 or 1.
6. The objective is to reach 21 or get closer to 21 than the opponent without exceeding it.
7. A score exceeding 21 is considered a bust.

## How to Run

1. Download or clone the repository.
2. Open the project folder in Visual Studio Code.
3. Ensure Python is installed.
4. Execute the following command:

```bash
python "Black Jack List.py"
```

No external libraries are required.

## Sample Output

```text
Do you want to play a game of Blackjack?
Type 'y' or 'n': y

Your cards: [10, 6], current score: 16
Computer's first card: 10

Type 'y' to get another card, type 'n' to pass: y

Your cards: [10, 6, 4], current score: 20
Computer's first card: 10

Type 'y' to get another card, type 'n' to pass: n

Your final hand: [10, 6, 4], current score: 20
Computer's final hand: [10, 8], final score: 18

You win
```

## Future Improvements

- Implement modular programming using functions.
- Add input validation and exception handling.
- Improve Blackjack and Ace handling rules.
- Add a replay option.
- Implement a scoreboard.
- Develop a graphical user interface.
- Convert the game into a web application using Django.

## Learning Outcomes

Through this project, I improved my understanding of Python programming, list manipulation, randomization, control flow, logical decision-making and interactive game development.

## Author

**Nitharsan Ramesh**

GitHub: https://github.com/Nitharsan-coder
