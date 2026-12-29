# # Guided exercises (essais.py)

We’ll work through these together during the session. You can also complete them on your own in a file called essais.py.

1. What are the types of `12`, `"12"`, and `12.5`? Answer first, then check with `type()`.
2. Ask for a number and display twice its value. First, try without `int()`. What happens?
3. Let `a = 1` and `b = 2`. Swap their values. Explain how you’ll do it aloud, then write the code.

Introducing yourself
It’s the first day. The program greets each person who arrives.

The program asks for the person’s first name and then their age. It displays a sentence containing both.

Example:

First name: Lina
Age: 22
Hello Lina, you are 22 years old.
To help you: `input()` always returns text. Use `int()` to convert it to an integer.

Success criteria
The age is converted using `int()`.
The sentence uses an f-string.
File: `se_presenter.py`

Distance between two points
On a map, your house is at point (x1, y1), and the shop is at point (x2, y2). What is the straight-line distance between them?

The program asks for x1, y1, x2, and y2, in that order, then displays the distance to two decimal places.

Example:

x1: 0
y1: 0
x2: 3
y2: 4
Distance: 5.00
To help you: the formula is provided, so you don’t need to memorize it: the square root of (x2 − x1)² + (y2 − y1)². In Python, write a square as `** 2` and the square root as `math.sqrt()`, after `import math`.

Success criteria
Decimal and negative numbers work.
The inputs -1, 0.5, 2, and 4.5 also produce 5.00.
File: `distance_entre_deux_points.py`

Bonus: Choose one
Try these after completing the challenges.

Bonus: Duration
A grand taxi ride lasted 3,725 seconds. That’s not easy to read.

The program asks for a duration in seconds, then displays the same duration in hours, minutes, and seconds.

Example:
Duration in seconds: 3725
1 hour 02 minutes 05 seconds
To help you: `3725 // 3600` gives the number of whole hours. `3725 % 3600` gives the remainder.

File: `bonus_duree.py`

Bonus: Giving change
At the shop, you need to give 87 DH in change using as few bills and coins as possible.

The program asks for the amount to change as a whole number. It displays the number of 50 and 20 bills and 10, 5, 2, and 1 coins needed.

Example:
Change due: 87
50 bills: 1
20-denomination bills: 1
Pieces of 10: 1
Pieces of 5: 1
Pieces of 2: 1
Pieces of 1: 0
To help you: start with the largest denomination. Use `//` to count the bills or coins, and `%` to keep the remainder for the next denomination.

File: `bonus_rendre_la_monnaie.py`
