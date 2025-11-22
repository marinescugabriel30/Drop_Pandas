"""
25) Window ponderată: calculează media mobilă ponderată custom (folosind rolling.apply).
"""
import pandas as pd
import numpy as np

# Creeaza o serie zilnica
date = pd.date_range(start='2025-01-01', periods=10, freq='D')
valori = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

df = pd.DataFrame({'Data': date, 'Valoare': valori})
df.set_index('Data', inplace=True)

# Definește o fereastra de 3 zile
window_size = 3

# Definește ponderile (ex: mai mare pentru zile recente)
ponderi = np.array([0.2, 0.3, 0.5])

# Functie pentru media ponderata
def media_ponderata(x):
    if len(x) != len(ponderi):
        return np.nan
    return np.dot(x, ponderi)

# Aplica rolling cu functia custom
df['Media_ponderata'] = df['Valoare'].rolling(window=window_size).apply(media_ponderata, raw=True)

# Afiseaza rezultatul
print(df)
