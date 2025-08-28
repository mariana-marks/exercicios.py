import json

# String JSON
dados_json = '{"produto": "caderno", "preco": 12.5, "estoque": 30}'

# 1. Converter pra dicionario Python
dados = json.loads(dados_json)

#2. Acessar e imprimir os valores
print("produto:", dados["produto"], "preço:", dados["preco"])