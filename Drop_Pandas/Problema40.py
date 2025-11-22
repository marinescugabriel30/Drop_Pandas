"""
40) Expanding: calculează media cumulativă și deviația standard cumulativă pe o serie; interpretează.
"""
import pandas as pd

# Creeaza o serie de exemplu
df = pd.DataFrame({
    'Valori': [10, 20, 30, 40, 50, 60]
})

# Media cumulativa
df['Media_cumulativa'] = df['Valori'].expanding().mean()

# Deviatia standard cumulativa
df['Std_cumulativa'] = df['Valori'].expanding().std()

# Afiseaza rezultatul
print(df)
