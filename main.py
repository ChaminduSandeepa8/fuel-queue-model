import pandas as pd
import random

data = []
for day in range(180):
    day_of_week = day % 7
    for hour in range(24):

        if 0<= hour <=4:
            queue_length = random.randint(0,5)
        elif 7<= hour <= 9:
            queue_length = random.randint(20,40)
        elif 17<= hour <= 19:
            queue_length = random.randint(40,60)
        else:
            queue_length = random.randint(0,15)

        data.append([day, hour, queue_length])

df = pd.DataFrame(data, columns=['Day_of_Week', 'Hour_of_Day', 'Queue_Length'])
df.to_csv('dummy_fuel_data.csv', index=False)
print("succusess full")















