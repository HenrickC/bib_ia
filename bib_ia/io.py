import numpy as np
import os

def carregar_dados(caminho):
    #Lê um arquivo .txt ou .csv contendo números e retorna uma lista.

    if not os.path.exists(caminho):
        raise FileNotFoundError(f"❌ bib_ia: O arquivo {caminho} nao foi encontrado!")
    try:
        #o numpy consegue ler arquivos com delimitadores(virgula ou espaço)
        dados = np.loadtxt(caminho, delimiter=None)
        return dados.toList()
    except Exception as e:
        raise ValueError(f"❌ bib_ia: Erro ao processar o arquivo. Verifique se possui apenas numeros. {e}")  