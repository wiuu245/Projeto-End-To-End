import pandas as pd
from sqlalchemy import create_engine


dados_filamentos = [
    {'nome': 'PLA Basic White', 'tipo': 'PLA', 'cor': 'Branco', 'estoque_kg': 2.5, 'preco_kg': 95.00, 'temp_bico': 200},
    {'nome': 'ABS Industrial Black', 'tipo': 'ABS', 'cor': 'Preto', 'estoque_kg': 1.2, 'preco_kg': 110.00, 'temp_bico': 240},
    {'nome': 'PETG Translucent', 'tipo': 'PETG', 'cor': 'Transparente', 'estoque_kg': 0.8, 'preco_kg': 125.00, 'temp_bico': 235},
    {'nome': 'TPU Flexible Red', 'tipo': 'TPU', 'cor': 'Vermelho', 'estoque_kg': 0.5, 'preco_kg': 180.00, 'temp_bico': 220},
    {'nome': 'PLA Silk Gold', 'tipo': 'PLA', 'cor': 'Dourado', 'estoque_kg': 1.5, 'preco_kg': 140.00, 'temp_bico': 210},
    {'nome': 'ABS Red Strong', 'tipo': 'ABS', 'cor': 'Vermelho', 'estoque_kg': 0.4, 'preco_kg': 105.00, 'temp_bico': 245}
]

df_raw = pd.DataFrame(dados_filamentos)


engine = create_engine('sqlite:///estoque_3d.db')
df_raw.to_sql('filamentos', con=engine, if_exists='replace', index=False)

print("Pipeline: Dados de filamentos armazenados com sucesso!")

query = """
SELECT 
    tipo, 
    COUNT(*) as total_skus, 
    SUM(estoque_kg) as total_peso,
    AVG(preco_kg) as preco_medio
FROM filamentos
GROUP BY tipo
ORDER BY total_peso DESC
"""

df_analise = pd.read_sql(query, con=engine)
print(df_analise) 