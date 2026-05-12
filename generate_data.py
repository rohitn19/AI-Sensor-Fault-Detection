import pandas as pd
import numpy as np

n = 1000
date_time = pd.date_range(start="2024-01-01", periods=n, freq="H")

temperature = []
fault = []

temp = 25  # initial temperature

for i in range(n):

    # 🔹 Add normal fluctuation
    temp += np.random.normal(0, 0.5)

    # 🔹 Gradual drift (heating issue)
    if 200 < i < 300:
        temp += 0.2

    # 🔹 Sudden spike (fault event)
    if i in range(500, 520):
        temp += np.random.uniform(3, 5)

    # 🔹 Cooling drop (fault)
    if 700 < i < 720:
        temp -= 0.3

    temperature.append(temp)

    # 🔥 Fault logic based on PATTERN (not single value)
    if i > 10:
        recent = temperature[-10:]

        # Condition 1: continuous rise
        if all(x < y for x, y in zip(recent, recent[1:])): 
            fault.append(1)

        # Condition 2: sudden jump
        elif max(recent) - min(recent) > 8:
            fault.append(1)

        # Condition 3: abnormal range
        elif temp > 40 or temp < 5:
            fault.append(1)

        else:
            fault.append(0)
    else:
        fault.append(0)

df = pd.DataFrame({
    "Date_Time": date_time,
    "Temperature": temperature,
    "Fault": fault
})

df.to_csv("data/sensor_data.csv", index=False)

print("✅ Complex time-series data generated!")