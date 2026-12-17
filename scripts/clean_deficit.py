import pandas as pd

# load raw eurostat tsv
df = pd.read_csv('estat_tec00127.tsv', sep='\t')

# split the combined first column
first_col = df.columns[0]
df[['freq', 'unit', 'sector', 'na_item', 'geo']] = df[first_col].str.split(',', expand=True)
df = df.drop(columns=[first_col])
df.columns = df.columns.str.strip()

# reshape years into one column
years = [c for c in df.columns if c.isdigit()]
df = df.melt(
    id_vars=['freq', 'unit', 'sector', 'na_item', 'geo'],
    value_vars=years,
    var_name='year',
    value_name='deficit_surplus'
)

# clean numbers and types
df['year'] = df['year'].astype(int)
df['deficit_surplus'] = df['deficit_surplus'].astype(str).str.replace(r'[^0-9.-]', '', regex=True)
df['deficit_surplus'] = pd.to_numeric(df['deficit_surplus'], errors='coerce')

# keep % of GDP only and save
df_pct = df[df['unit'] == 'PC_GDP']
df_pct.to_csv('clean_tec00127.csv', index=False)

print(df_pct.head(10))