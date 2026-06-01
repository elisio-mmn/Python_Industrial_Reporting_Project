import pandas as pd

df = pd.read_excel(r'C:\Users\elisi\OneDrive\Área de Trabalho\Mudança de VIDA\industrial_reporting_raw.xlsx')

# cleaning
df = df.dropna()

# KPI calculations
total_production = df['Production'].sum()
avg_yield = df['Yield'].mean()
total_defects = df['Defects'].sum()
total_downtime = df['Downtime_min'].sum()

summary = pd.DataFrame({
    'KPI':['Total Production','Average Yield','Total Defects','Total Downtime'],
    'Value':[total_production,avg_yield,total_defects,total_downtime]
})

summary.to_excel(
    r'C:\Users\elisi\OneDrive\Área de Trabalho\Mudança de VIDA\industrial_kpi_report.xlsx',
    index=False
)

print("Report generated successfully.")
print(summary)