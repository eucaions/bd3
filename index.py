import pandas as pd

path = 'animal_data_dirty1.csv'

df = pd.read_csv(path, sep=';')

df.drop('Animal code', axis=1, inplace=True)
df = df.dropna(subset=['Animal type'])

df.rename(columns={'Animal type' : 'Animal_type', 'Weight kg' : 'Weight_kg', 'Body Length cm' : 'Body_length_cm', 'Animal name' : 'Animal_name', 'Observation date' : 'Observation_date', 'Data compiled by' : 'Data_compiled_by' }, inplace=True)

mapeamento_animais = {
    'European bison™': 'european bison', 
    'European bisson': 'european bison', 
    'European buster': 'european bison',
    'lynx?': 'lynx',
    'red squirel': 'red squirrel', 
    'red squirrell': 'red squirrel',
    'ledgehod' : 'hedgehog',
    'wedgehod' : 'hedgehog',
}

mapeamento_paises = {
    'CC' : 'Czech Republic',
    'CZ' : 'Czech Republic',
    'HU' : 'Hungary',
    'Hungry' : 'Hungary',
    'DE' : 'Germany,',
    'PL' : 'Poland'
}
valores_padrao = {
    'Weight_kg' : df['Weight_kg'].mean(),
    'Body_length_cm' : df['Body_length_cm'].mean(),
    'Gender' : 'not determined',
    'Animal_name' : 'unknown',
}


df['Animal_type'] = df['Animal_type'].replace(mapeamento_animais)
df['Country'] = df['Country'].replace(mapeamento_paises)
df = df.fillna(value=valores_padrao)



df['Observation_date'] = pd.to_datetime(df['Observation_date'], format='mixed', dayfirst=True)
df2 = df.groupby('Country').count()
print(df)