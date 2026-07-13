import numpy as np
import pandas as pd
import random


senior_n = np.random.randint(50, 75)
junior_n = np.random.randint(70, 75)

senior_df = pd.DataFrame(columns=["id", "Name", "Group"])
junior_df = pd.DataFrame(columns=["id", "Name"])

for i in range(1, senior_n+1):
    senior_df.loc[i] = [680710000 + np.random.randint(1, 999) ,f'senior {i:02d}',np.random.choice(['A', 'B'])]
    junior_df.loc[i] = [690710000 + np.random.randint(1, 999), f'junior {i:02d}']

junior_ramdom = junior_df.sample(frac=1)
senior_A = senior_df.query(' Group == "A" ')
senior_b = senior_df.query(' Group == "B" ') 

print(senior_A)