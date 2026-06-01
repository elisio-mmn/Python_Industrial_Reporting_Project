import pandas as pd
import random
from datetime import datetime, timedelta

plants = ['Plant A','Plant B','Plant C']
processes = ['Coking','Sintering','Blast Furnace','Carbochemical']

rows=[]

start_date = datetime(2026,1,1)

for i in range(120):

    date = start_date + timedelta(days=i)

    row = {
        'Date':date.strftime('%Y-%m-%d'),
        'Plant':random.choice(plants),
        'Process':random.choice(processes),
        'Production':random.randint(1000,1800),
        'Defects':random.randint(5,40),
        'Downtime_min':random.randint(10,90),
        'Yield':round(random.uniform(94.5,99.5),2)
    }

    rows.append(row)

df = pd.DataFrame(rows)

df.to_excel(
r'C:\Users\elisi\OneDrive\Área de Trabalho\Mudança de VIDA\industrial_reporting_raw.xlsx',
index=False
)

print("Dataset generated successfully.")
print(df.head())