import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/ssh_logs.csv")

plt.scatter(data["attempts"], data["time_interval"])
plt.xlabel("Attempts")
plt.ylabel("Time Interval")
plt.title("SSH Behavior Analysis")
plt.show()
