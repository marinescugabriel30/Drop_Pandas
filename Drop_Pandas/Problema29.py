"""
29) Shift & diff: calculează diferențe între rânduri succesive pe o coloană; folosește shift pentru a crea features.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Zi': pd.date_range(start='2025-09-01', periods=7, freq='D'),
    'Vanzari': [100, 120, 115, 130, 125, 140, 150]
})
df.set_index('Zi', inplace=True)

# Calculeaza diferenta fata de ziua anterioara
df['Delta'] = df['Vanzari'].diff()

# Creeaza feature: vanzari din ziua anterioara
df['Lag_1'] = df['Vanzari'].shift(1)

# Creeaza feature: vanzari cu 2 zile in urma
df['Lag_2'] = df['Vanzari'].shift(2)

# Afiseaza rezultatul
print(df)
