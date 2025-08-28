import json

dados = {"filme": "matrix", "ano": 1999, "genero": "ficçao cientifica"}

dados_json = json.dumps(dados, indent=4,ensure_ascii=False)

print(dados_json)

