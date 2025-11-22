"""
14) Date-time parse: pd.to_datetime pe coloană; extrage an, lună, zi, zi_săptămânii.
"""
import pandas as pd

# Creeaza un DataFrame cu date calendaristice
df = pd.DataFrame({
    'Data': ['2025-01-15', '2025-03-22', '2025-07-05', '2025-12-31']
})

# Converteste coloana 'Data' in tip datetime
df['Data'] = pd.to_datetime(df['Data'])

# Extrage componentele: an, luna, zi, zi_saptamanii
df['An'] = df['Data'].dt.year
df['Luna'] = df['Data'].dt.month
df['Zi'] = df['Data'].dt.day
df['Zi_saptamanii'] = df['Data'].dt.day_name()

print(df)
