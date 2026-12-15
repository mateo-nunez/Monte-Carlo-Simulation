import random
import numpy as np

vector = np.zeros(13, dtype=int)
vector2 = np.zeros(13, dtype=int)
vector3 = [1,2,3,4,5,6]

def dice_roll_sum():

  dice1 = random.randint(1,6)
  dice2 = random.randint(1,6)

  result = dice1 + dice2

  return result

def dices_sum_different_forms(target_sum):

  n = 0
  for i in range(6):
    for j in range(6):
      if vector3[i] + vector3[j] == sum:
        n += 1

  return n


for i in range(200000):

  sumDices = dice_roll_sum()

  vector[sumDices] += 1

  if(vector2[sumDices] == 0):
    formDices = dices_sum_different_forms(sumDices)
    vector2[sumDices] = formDices

for i in range(2,13):

  print(f"Suma: {i} \tNumero de sumas totales:{vector[i]} \tCantidad de formas diferente para esta suma:{vector2[i]}")
  print("\n")
