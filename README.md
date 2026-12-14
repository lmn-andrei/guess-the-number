# Guess the number

A small terminal game: the computer picks a secret number from 1 to 10 and you
have 3 tries to guess it. After each wrong guess it tells you whether your guess
was too low or too high.

My first Python program, written on my third day of learning.

## How to run

```
python game.py
```

Example game:

```
Guess: 3
Too small
Guess: 9
Too big
Guess: 7
You guessed in 3 tries
```

## What I learned

- `while` with two conditions joined by `and` (not guessed yet **and** still has tries)
- `random.randint` for the secret number
- `input` and `int()` to read a number from the keyboard
- after the loop, an `if` that checks why it stopped: guessed, or out of tries
