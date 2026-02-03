import random
import csv

with open("data/ssh_logs.csv", "a", newline="") as f:
    writer = csv.writer(f)

    for _ in range(10):
        ip = f"192.168.1.{random.randint(1,50)}"
        attempts = random.randint(1,40)
        interval = random.randint(30,500)
        success = 1 if attempts < 5 else 0

        writer.writerow([ip, attempts, interval, success])

print("New logs collected")
