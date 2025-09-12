import json
from pathlib import Path

nome_arquivo = 'cadastrar_time.json'
ARQUIVO = Path (nome_arquivo)
def carregando_times():
    try:
        if not ARQUIVO.exists():
         return []
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            dados = json.load(f)
            return dados
    except:
        print('problema no erro do arquivo')

def cadastrar_time(lista_times):
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            json.dump(lista_times,f,ensure_ascii=False, indent=2)
    except:
        print('problema no cadastro do time')