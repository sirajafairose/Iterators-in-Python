#Sensor Alert System

import random

# Sensor simulator function
def read_sensor():
    return random.randint(0, 99)   # sensor generates values 0–99

# Use iter(callable, sentinel)
for value in iter(read_sensor, 99):   # stops automatically when value == 99
    print(f"Sensor reading: {value}")

print("⚠️ Critical Alert! Value 99 reached. Stopping sensor.")
