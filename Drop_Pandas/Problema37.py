"""
37) MultiIndex avansat: creează MultiIndex din coloane; selectează cu .loc pe niveluri; sortează indexul.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Oras': ['Bucuresti', 'Bucuresti', 'Cluj', 'Cluj', 'Iasi', 'Iasi'],
    'An': [2022, 2023, 2022, 2023, 2022, 2023],
    'Vanzari': [1000, 1200, 800, 950, 600, 700]
})

# Creeaza MultiIndex din coloanele 'Oras' si 'An'
df_multi = df.set_index(['Oras', 'An'])

# Sorteaza indexul
df_multi = df_multi.sort_index()

# Selectie: toate vanzarile din Cluj
cluj = df_multi.loc['Cluj']

# Selectie: vanzarile din Iasi in 2023
iasi_2023 = df_multi.loc[('Iasi', 2023)]

# Afiseaza rezultatele
print("DataFrame cu MultiIndex:")
print(df_multi)

print("\nVanzari Cluj:")
print(cluj)

print("\nVanzari Iasi 2023:")
print(iasi_2023)
