Este projeto demonstra a construção de um pipeline de dados completo para a gestão de estoque de materiais de impressão 3D. O fluxo abrange desde a estruturação de dados brutos e armazenamento em banco de dados relacional até a análise exploratória e visualização de insights.
O objetivo é fornecer uma ferramenta de controle para operações de manufatura aditiva, permitindo identificar padrões de consumo, custos de estoque e necessidade de reposição de filamentos de forma automatizada.

Linguagem: Python 3.x
Manipulação de Dados: Pandas
Banco de Dados: SQLite & SQLAlchemy
Visualização: Matplotlib & Seaborn
Ambiente: VS Code & Jupyter Notebook

O script pipeline_estoque.py processa os dados brutos, aplica transformações e persiste as informações em um banco de dados SQL local.
O notebook analise_estoque.ipynb consome os dados do banco via consultas SQL e gera as visualizações estratégicas.
