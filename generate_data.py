import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

regions = ['朝阳区', '海淀区', '西城区', '东城区', '丰台区', '石景山区', '通州区', '昌平区']

n_records = 5000

data = []
start_date = datetime(2024, 3, 1)

probabilities = [0.02, 0.01, 0.01, 0.01, 0.02, 0.04, 0.08, 0.10,
                 0.09, 0.07, 0.06, 0.06, 0.06, 0.05, 0.05, 0.05,
                 0.06, 0.08, 0.09, 0.07, 0.05, 0.04, 0.03, 0.02]
probabilities = np.array(probabilities)
probabilities = probabilities / probabilities.sum()

for i in range(n_records):
    order_id = f'ORD{str(i+1).zfill(6)}'
    
    start_region = random.choice(regions)
    end_region = random.choice(regions)
    while end_region == start_region:
        end_region = random.choice(regions)
    
    hour = int(np.random.choice(range(24), p=probabilities))
    
    if 7 <= hour <= 9 or 17 <= hour <= 19:
        duration = np.random.normal(25, 10)
    else:
        duration = np.random.normal(20, 8)
    duration = max(3, min(118, duration))
    
    fare = duration * np.random.uniform(1.5, 2.5) + np.random.uniform(5, 15)
    
    trip_time = start_date + timedelta(hours=hour, minutes=random.randint(0, 59))
    
    data.append({
        '订单ID': order_id,
        '起点区域': start_region,
        '终点区域': end_region,
        '出行时长': round(duration, 1),
        '车费': round(fare, 2),
        '出行时间': trip_time.strftime('%Y-%m-%d %H:%M')
    })

for _ in range(50):
    order_id = f'ORD{str(len(data)+1).zfill(6)}'
    start_region = random.choice(regions)
    end_region = random.choice(regions)
    while end_region == start_region:
        end_region = random.choice(regions)
    hour = random.randint(0, 23)
    duration = random.choice([0.5, 1, 1.5, 2, 120, 125, 130])
    fare = duration * 2 + 10
    trip_time = start_date + timedelta(hours=hour, minutes=random.randint(0, 59))
    
    data.append({
        '订单ID': order_id,
        '起点区域': start_region,
        '终点区域': end_region,
        '出行时长': duration,
        '车费': round(fare, 2),
        '出行时间': trip_time.strftime('%Y-%m-%d %H:%M')
    })

df = pd.DataFrame(data)
df.to_csv('ride_data.csv', index=False, encoding='utf-8-sig')
print(f"数据已生成，共 {len(df)} 条记录")
print(f"\n数据预览：")
print(df.head(10))
