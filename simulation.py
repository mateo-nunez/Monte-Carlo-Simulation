import random
import numpy as np

vector = np.zeros(13, dtype=int)
vector2 = np.zeros(13, dtype=int)
vector3 = [1, 2, 3, 4, 5, 6]
matrix = np.zeros((13, 2), dtype=float)  # PROB. VECTOR. [0] EMP., [1] THEOR.

rolls = 200000
possible_pairs = 36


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


for roll in range(rolls):
    sumDices = dice_roll_sum()

    vector[sumDices] += 1


for i in range(2, 13):
    forms = dices_sum_different_forms(i)
    vector2[i] = forms


for i in range(2, 13):
    matrix[i][0] = vector[i] / rolls
    matrix[i][1] = vector2[i] / possible_pairs
    error = abs(matrix[i][0] - matrix[i][1])

    print(
        f"Sum: {i}\nTotal number of sums:\t{vector[i]}\nNumber of different ways for this sum:\t{vector2[i]}\nEmpirical probability:\t{matrix[i][0]:.4f}\nTheoretical probability:\t{matrix[i][1]:.4f}\nError:\t{error:.8f}"
    )

    print("\n")
