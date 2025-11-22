"""
44) Read Excel: încarcă un fișier Excel cu mai multe foi; concatenează foile relevante vertical.
"""
import pandas as pd

# Nume fisier Excel
fisier = 'date_clienti.xlsx'

# Listeaza toate foile disponibile
foi = pd.ExcelFile(fisier).sheet_names

# Selecteaza doar foile relevante (ex: cele care contin "2023")
foi_relevante = [f for f in foi if '2023' in f]

# Citeste si concateneaza foile relevante
df_concat = pd.concat([pd.read_excel(fisier, sheet_name=f) for f in foi_relevante], ignore_index=True)

# Afiseaza rezultatul
print(df_concat)
