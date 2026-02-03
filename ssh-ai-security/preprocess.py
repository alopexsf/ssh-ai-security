import pandas as pd

data = pd.read_csv("data/ssh_logs.csv")

X = data[["attempts", "time_interval"]]
y = data["success"]

X.to_csv("data/X.csv", index=False)
y.to_csv("data/y.csv", index=False)

print("Preprocessing done")
