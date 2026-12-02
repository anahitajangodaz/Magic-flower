"""
Project 2 - Magic Flower (a word guessing game)

Guess the secret word one letter at a time.
Every wrong letter draws one petal of a flower.
If the flower has 6 petals, the game is over.
Type ? to see one letter of the word (it costs one petal).
"""

import turtle

# A list of (word, hint), like the (name, score) records in Lab 5
words = [
    ("python", "The language we learned in COMP115"),
    ("turtle", "It drew our mandala in Lab 8"),
    ("tuple", "Like a list, but you cannot change it"),
    ("assert", "We use it to test our functions"),
    ("function", "We create it with def"),
    ("vancouver", "A big city in BC"),
    ("capilano", "The name of our university"),
]

# One color for each petal
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']


def hide_word(secret, guessed):
    """
    Return the word with '_' for the letters not guessed yet.

    E.g.,
    >>> hide_word("apple", set("p"))
    '_ p p _ _ '
    """
    res = ''
    for c in secret:
        if c in guessed:
            res = res + c + ' '
        else:
            res = res + '_ '
    return res


assert hide_word("apple", set("p")) == "_ p p _ _ "
assert hide_word("cat", set("cat")) == "c a t "


def is_word_found(secret, guessed):
    """
    Return True if all the letters of the word are guessed, otherwise False.

    E.g.,
    >>> is_word_found("cat", set("cat"))
    True
    """
    for c in secret:
        if c not in guessed:
            return False
    return True


assert is_word_found("cat", set("cat")) == True
assert is_word_found("cat", set("ca")) == False


def get_hint_letter(secret, guessed):
    """
    Return the first letter of the word that is not guessed yet.

    E.g.,
    >>> get_hint_letter("apple", set("ap"))
    'l'
    """
    for c in secret:
        if c not in guessed:
            return c
    return ''


assert get_hint_letter("apple", set("ap")) == "l"
assert get_hint_letter("cat", set()) == "c"


def get_rating(words_found):
    """
    Return a rating for the number of words found.

    E.g.,
    >>> get_rating(5)
    'Python Legend'
    """
    if words_found >= 5:
        return "Python Legend"
    elif words_found >= 3:
        return "Great Player"
    elif words_found >= 1:
        return "Good Start"
    else:
        return "Keep Practicing"


assert get_rating(5) == "Python Legend"
assert get_rating(3) == "Great Player"
assert get_rating(0) == "Keep Practicing"


def draw_circles(t, size, decrease_amount):
    """
    Draw 4 circles, each one smaller than the one before (from Lab 8).
    """
    for _ in range(4):
        t.circle(size)
        size = size - decrease_amount


def draw_petal(t, color):
    """
    Draw one petal. 6 petals * 60 degrees = 360 degrees, a full flower.
    """
    t.color(color)
    draw_circles(t, 80, 15)
    t.right(60)


def play_word(t, secret, hint, wrong):
    """
    Play one word and return the number of wrong guesses.
    """
    guessed = set()
    print("")
    print("Hint:", hint)

    for _ in range(50):
        if wrong == 6:
            print("The flower is complete! The word was:", secret)
            return wrong
        if is_word_found(secret, guessed):
            print("You found the word:", secret)
            return wrong

        print("")
        print("Word:", hide_word(secret, guessed))
        print("Petals left:", 6 - wrong)
        guess = input("Guess a letter (or ? for a hint): ").lower()

        if guess == '':
            print("Please type a letter.")
        elif guess == '?':
            letter = get_hint_letter(secret, guessed)
            print("The word has the letter:", letter)
            guessed.add(letter)
            draw_petal(t, colors[wrong])
            wrong += 1
        elif guess in guessed:
            print("You already tried this letter.")
        elif guess in secret:
            print("Correct!")
            guessed.add(guess)
        else:
            print("Wrong! A petal grows.")
            guessed.add(guess)
            draw_petal(t, colors[wrong])
            wrong += 1
    return wrong


def play_game():
    """
    Play all the words, then show the final report.
    """
    drawing_screen = turtle.Screen()
    drawing_screen.bgcolor('black')
    t = turtle.Turtle()
    t.speed(0)

    print("====== MAGIC FLOWER ======")
    print("Every wrong letter grows a petal. 6 petals and the game is over!")
    name = input("What is your name? ")

    wrong = 0
    words_found = 0
    for word, hint in words:
        if wrong < 6:
            wrong = play_word(t, word, hint, wrong)
            if wrong < 6:
                words_found += 1

    print("")
    print("====== FINAL REPORT ======")
    print("Player:", name)
    print("Words found:", words_found)
    print("Rating:", get_rating(words_found))
    drawing_screen.mainloop()  # Wait for the user to close the drawing screen


if __name__ == "__main__":
    play_game()
