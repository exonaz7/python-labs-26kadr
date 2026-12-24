import csv
import random
rng = random.Random(42)
with open("robots.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["battery", "temperature", "errors", "service"])
    for _ in range(240):
        battery = rng.randint(10, 100)
        temperature = rng.randint(25, 90)
        errors = rng.randint(0, 8)
        risk = (battery < 30) or (temperature > 72 and errors >= 3) or errors >= 7
        label = int(risk) ^ int(rng.random() < 0.06)
        writer.writerow([battery, temperature, errors, label])
