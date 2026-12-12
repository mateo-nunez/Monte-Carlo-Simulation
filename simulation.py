import random
import numpy as np

vector = np.zeros(13, dtype=int)

def dice_roll_sum():

  dice1 = random.randint(1,6)
  dice2 = random.randint(1,6)

  result = dice1 + dice2

  return result


for i in range(200000):

  sumDices = dice_roll_sum()

  vector[sumDices] += 1


for i in range(2,13):

  print(vector[i])
