"""
16) Rolling window: media mobilă pe 7 zile pentru o coloană; adaugă ca nouă coloană.
"""
import pandas as pd
import numpy as np

# Creeaza o serie zilnica
date = pd.date_range(start='2025-01-01', end='2025-01-31', freq='D')
np.random.seed(42)
valori = np.random.randint(50, 150, size=len(date))

# Creeaza DataFrame
df = pd.DataFrame({'Data': date, 'Vanzari': valori})
df.set_index('Data', inplace=True)

# Calculeaza media mobila pe 7 zile
df['Media_7zile'] = df['Vanzari'].rolling(window=7).mean()

print(df.head(10))
