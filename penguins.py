import penguins as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('penguins') 
df = df.dropna() 

print("First 5 rows: ")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Species:", df['species'].unique())
print("Islands:", df['island'].unique())

sns.hisplot(data=df, x='body_mass_g', bins=20, color='steelblue')
plt.title('Distribution of Penguin Body Mass')
plt.xlabel('Body Mass(grams)')
plt.ylabel('Count') 
plt.show()

sns.kpeplot(data=df, x='flipper_length_mm', hue='species', fill=True)
plt.title('Flipper Length Shape by Species (KDE)')
plt.xlabel('Flipper Length(mm)')
plt.show()

sns.scatterplot(data=df, x='flipper_length_mm', y='body_mass_g', hue='species')
plt.titel('Flipper Length vs Body Mass by Species')
plt.xlabel("Flipper Length (mm)")
plt.ylabel("Body Mass (grams)")
plt.show()

corr = df.corr(numeric_only=True)
print("Correlatin table:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Correclation Heatmap - Penguin Measurements")
plt.show()
