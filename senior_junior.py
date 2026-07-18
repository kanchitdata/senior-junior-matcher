import numpy as np
import pandas as pd

np.random.seed(1)

senior = pd.read_csv("/home/kanchit.data/Coding/random_senior_junior/senior_sample", index_col=0)
junior = pd.read_csv("/home/kanchit.data/Coding/random_senior_junior/Junior_sample",index_col=0)

# print(senior.head(), "\n")
# print(junior.head())
junior = junior.sample(frac=1, ignore_index=1)
senior = senior.sample(frac=1, ignore_index=1)

senior_A = senior.query("Group=='A'").drop(columns="Group")
senior_B = senior.query("Group=='B'").drop(columns="Group")

# print(len(senior_A), len(senior_B), len(junior))

# to_dict เปลี่ยน df เป็น dictionary
senior_A = senior_A.to_dict('records')
senior_B = senior_B.to_dict('records')
junior_list = junior.to_dict('records')

np.random.shuffle(junior_list)


count_A = len(senior_A)
junior_for_A = junior_list[:count_A] # แบ่งน้องให้พี่กลุ่ม A และ B
junior_for_B = junior_list[count_A:]

for i in range(len(senior_A)):
    senior_A[i]["น้องรหัส"] = f"{junior_for_A[i]['id']} {junior_for_A[i]["Name"]}" # ต่อรหัส นศ กับ รหัส.นศ เป้นอันเดียวกัน

for i in range(len(senior_B)):
    senior_B[i]["น้องรหัส"] = f"{junior_for_B[i]['id']} {junior_for_B[i]["Name"]}" 



senior_df_A = pd.DataFrame(senior_A)
senior_df_B = pd.DataFrame(senior_B)
junior_df = junior

junior = pd.DataFrame({'น้องรหัส': [f"{j["id"]} {j["Name"]}" for j in junior_for_B]})
assigned_juniors = set(senior_df_A["น้องรหัส"].tolist() + senior_df_B["น้องรหัส"].tolist())

junior_remains = junior_df[~junior_df.apply(lambda x: f"{x['id']} {x["Name"]}" in assigned_juniors, axis=1)] 

junior_remains = junior_remains.sample(frac=1, ignore_index=1)
num_seniors_B = len(senior_B)

for i in range(len(junior_remains)):
    rem_j = junior_remains.iloc[i]
    target_idx = i % num_seniors_B 
    senior_B[target_idx]["น้องรหัส"] = f"{senior_B[target_idx]['น้องรหัส']}, {rem_j['id']} {rem_j['Name']}"

senior_df_B = pd.DataFrame(senior_B)
result_df = pd.concat([senior_df_A, senior_df_B], axis=0, ignore_index=1)
result_df = result_df.sample(frac=1, ignore_index=1)

result_df.to_csv("result.csv", index=0)