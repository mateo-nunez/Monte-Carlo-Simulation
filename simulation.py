import random

import numpy as np
from tabulate import tabulate

import matplotlib.pyplot as plt

vector = np.zeros((13, 5), dtype=int)
vector2 = np.zeros(13, dtype=int)
vector3 = [1, 2, 3, 4, 5, 6]
matrix = np.zeros(
    (13, 3, 5), dtype=float
)  # *AXIS 1: PROB. AND ERROR OF VECTORS, [0] EMP., [1] THEOR. [2] ERROR.

max_rolls = 200000
rolls = [100, 1000, 10000, 100000, max_rolls]

possible_pairs = 36

# OUTPUT

headers = [
    "Sum",
    "Observed Count",
    "Diff. Ways",
    "Empirical Probability",
    "Theoretical Probability",
    "Error",
]


def dice_roll_sum():

    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    result = dice1 + dice2

    return result


def dices_sum_different_forms(target_sum):

    n = 0
    for i in range(6):
        for j in range(6):
            if vector3[i] + vector3[j] == target_sum:
                n += 1

    return n


def copy_vector(col):

    for i in range(2, 13):
        vector[i][col] = vector[i][4]


def prob_and_error_calc(i, k):

    matrix[i][0][k] = vector[i][k] / rolls[k]
    matrix[i][1][k] = vector2[i] / possible_pairs
    matrix[i][2][k] = abs(matrix[i][0][k] - matrix[i][1][k])


def rows_factory(k):

    rows = []

    print("\n")
    print(f"\t\t\tTotal number of simulations: {rolls[k]}")
    print("\n")

    for i in range(2, 13):
        rows.append(
            [
                i,
                vector[i][k],
                vector2[i],
                matrix[i][0][k],
                matrix[i][1][k],
                matrix[i][2][k],
            ]
        )

    print(
        tabulate(
            rows,
            headers,
            tablefmt="grid",
            floatfmt=(".0f", ".0f", ".0f", ".6f", ".6f", ".6f"),
        )
    )

    rows = []


def vector_logic():

    col = 0
    for roll in range(max_rolls):
        sumDices = dice_roll_sum()

        vector[sumDices][4] += 1

        if roll == 99:
            copy_vector(col)

        if roll == 999:
            col += 1
            copy_vector(col)

        if roll == 9999:
            col += 1
            copy_vector(col)

        if roll == 99999:
            col += 1
            copy_vector(col)


def prob_and_error():
    for i in range(2, 13):
        for k in range(5):
            prob_and_error_calc(i, k)


for i in range(2, 13):
    forms = dices_sum_different_forms(i)
    vector2[i] = forms

# *MAIN*

vector_logic()
prob_and_error()

for k in range(5):
    rows_factory(k)

x = np.arange(2, 13)

width = 0.35

fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharey=True, constrained_layout=True)

for k, ax in enumerate(axes.flat[:5]):
    ax.set_title(f"Two-dice sum: {rolls[k]} rolls")

    y_0 = matrix[2:13, 0, k]  # EMPIRICAL
    y_1 = matrix[2:13, 1, k]  # THEORETICAL

    b1 = ax.bar(x - width / 2, y_0, width, label="Empirical")
    b2 = ax.bar(x + width / 2, y_1, width, label="Theoretical")

    ax.set_xticks(x)
    ax.set_xlabel("Sum")
    ax.legend()

fig.suptitle("Two-dice sum distributions", fontsize=14)
axes[0, 0].set_ylabel("Probability")
axes[1, 0].set_ylabel("Probability")
axes.flat[5].set_visible(False)

plt.show()
