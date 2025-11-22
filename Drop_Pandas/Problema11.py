"""
11) Pivot table: pivot_table(index='categorie', columns='an', values='vanzari', aggfunc='sum'); NaN → 0.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'categorie': ['A', 'A', 'B', 'B', 'C'],
    'an': [2022, 2023, 2022, 2023, 2023],
    'vanzari': [100, 150, 200, None, 300]
})

# Creeaza pivot table cu suma vanzarilor
pivot = pd.pivot_table(
    df,
    index='categorie',
    columns='an',
    values='vanzari',
    aggfunc='sum',
    fill_value=0  # inlocuieste NaN cu 0
)

# Afiseaza rezultatul
print(pivot)
