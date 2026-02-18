import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv(r"C:\Users\HP\Desktop\OASIS_INFOBYTE\OIBSIP_TASK2\Unemployment in India.csv")
df.columns=df.columns.str.strip()
df['Date']=pd.to_datetime(df['Date'],dayfirst=True)
df=df.dropna()

plt.figure(figsize=(10,5))
sns.lineplot(x='Date',y='Estimated Unemployment Rate (%)',data=df)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12,6))
sns.barplot(x='Region',y='Estimated Unemployment Rate (%)',data=df)
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True),annot=True)
plt.tight_layout()
plt.show()

print(df['Estimated Unemployment Rate (%)'].describe())
print(df.loc[df['Estimated Unemployment Rate (%)'].idxmax()])
print(df.loc[df['Estimated Unemployment Rate (%)'].idxmin()])
