"""
26) Outliers: identifică outliers pe coloană numerică cu IQR; marchează într-o coloană booleană.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Valoare': [10, 12, 14, 15, 16, 18, 20, 22, 100]  # 100 este outlier
})

# Calculeaza Q1, Q3 si IQR
Q1 = df['Valoare'].quantile(0.25)
Q3 = df['Valoare'].quantile(0.75)
IQR = Q3 - Q1

# Define limitele
limita_inferioara = Q1 - 1.5 * IQR
limita_superioara = Q3 + 1.5 * IQR

# Marcheaza outlierii
df['Outlier'] = (df['Valoare'] < limita_inferioara) | (df['Valoare'] > limita_superioara)

# Afiseaza rezultatul
print(df)
