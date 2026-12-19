# Pset 1: Functions and Number Guesser

This lab is my first homework assignment given to develop my ability in writing Python functions to create a complete command line program. In this assignment, I practiced functions, loops, conditionals, strings, and user input. I also used tests to check my functions.

# Functions Cardio

`functions_cardio.py` contains nine functions that:

- Print a square of asterisks.
- Check whether a number is odd.
- Find the median of three numbers.
- Check whether a string is a palindrome.
- Calculate a factorial using a loop.
- Count vowels without treating uppercase letters differently.
- Check whether a string appears at the beginning or end of another string.
- Find the first longest string in a list.
- Generate a Collatz sequence.

Run the file and its included tests from this folder:

```bash
python functions_cardio.py
```

All nine test functions pass. A successful run prints `All tests passed!`.

# Number Guesser

`number_guesser.py` chooses a secret number between 1 and 1000.
The player guesses until they find it, with hints for guesses that are
too high or too low. The program counts valid guesses and starts a new
round after a win. Enter `bye` or `exit` to quit.

```bash
python number_guesser.py
```

The secret number is not printed. Input is stripped of extra spaces,
invalid or out-of-range guesses do not count as attempts, and a
first-guess win correctly says `1 attempt`.

## Revisions (Post-Review)

- Shortened the `longest_string` docstring in `functions_cardio.py` to stay under 80 characters.
- Updated `number_guesser.py` to strip/lowercase input, validate `1`–`1000` guesses before incrementing attempts, use `sys.exit(0)`, report `1 attempt` vs. `attempts`, and print a message between rounds.
- Verified with `python functions_cardio.py` and `python -m py_compile number_guesser.py`.