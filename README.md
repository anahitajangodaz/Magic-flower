# Magic Flower 

A word guessing game written in Python for COMP115 Project 2, by Anahita Jangodaz.

Guess the secret word one letter at a time. Every wrong letter draws one petal of a flower with turtle. If the flower gets 6 petals, the game is over. Type `?` to see one letter of the word, but it costs a petal.

## How to run

1. Install Python from [python.org](https://www.python.org/downloads/) or Coddy Tech Turtle panel.
2. Download `magic_flower.py`.
3. Open it in IDLE and press **F5**, or run this in a terminal:

   ```
   python magic_flower.py
   ```

4. Type your answers in the terminal. The flower appears in the turtle window.

## What the code uses

The game only uses concepts from the COMP115 labs:

| Lab | Concept | Where it is used |
|-----|---------|------------------|
| Lab 1 | `input()` and `print()` | Reading guesses and showing the word |
| Lab 3 | Functions and `assert` tests | Every function has unit tests |
| Lab 4 | `for` loops, `if / elif / else` | `is_word_found`, `get_rating`, the game loop |
| Lab 5 | Strings and tuples | `hide_word`, the `(word, hint)` list |
| Lab 6 | Sets | Remembering the guessed letters |
| Lab 8 | `turtle` and `draw_circles()` | Drawing the flower petals |

## Functions

- `hide_word(secret, guessed)`: shows the word with `_` for letters not guessed yet
- `is_word_found(secret, guessed)`: returns True when every letter is guessed
- `get_hint_letter(secret, guessed)`: finds the first missing letter for the `?` hint
- `get_rating(words_found)`: gives a rating at the end of the game
- `draw_circles(t, size, decrease_amount)` and `draw_petal(t, color)`: draw the flower
- `play_word(t, secret, hint, wrong)`: plays one word
- `play_game()`: runs the whole game and prints the final report
