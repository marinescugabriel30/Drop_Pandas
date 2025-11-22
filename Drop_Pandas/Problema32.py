"""
32) Cut & qcut: categorizează o coloană numerică în intervale egale (cut) și în cuantile (qcut).
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Scor': [45, 55, 60, 70, 75, 80, 85, 90, 95, 100]
})

# Categorizeaza in 3 intervale egale (cut)
df['Interval_cut'] = pd.cut(df['Scor'], bins=3)

# Categorizeaza in 4 cuantile egale (qcut)
df['Interval_qcut'] = pd.qcut(df['Scor'], q=4)

# Afiseaza rezultatul
print(df)
