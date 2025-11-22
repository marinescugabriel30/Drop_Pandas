"""
49) Performance: compară .apply pe rânduri vs vectorizare vs numexpr (.eval) pentru o formulă complexă.
"""
import pandas as pd
import unicodedata

# Creeaza un DataFrame cu nume similare
df = pd.DataFrame({
    'Nume': ['Ștefan', 'Stefan', 'STEFAN', 'Ion', 'ION', 'Maria', 'Măria']
})

# Functie pentru normalizare text
def normalize(text):
    if pd.isna(text):
        return ''
    text = unicodedata.normalize('NFKD', text)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return text.lower().strip()

# Creeaza o cheie normalizata
df['Cheie'] = df['Nume'].apply(normalize)

# Eliminare duplicate pe cheia curatata
df_deduplicat = df.drop_duplicates(subset='Cheie', keep='first')

# Afiseaza rezultatul
print(df_deduplicat[['Nume']])
