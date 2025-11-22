"""
48) Deduplicare aproape: identifică duplicate pe cheia text ignorând diacritice/majuscule; curăță înainte de deduplicare.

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
