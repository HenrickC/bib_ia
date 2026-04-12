import numpy as np

def validar_dados(dados):
    #Verifica se os dados sao validos para processamento
    arr = np.array(dados)
    #1. verifica se a lista não está vazia
    if arr.size == 0:
        raise ValueError("❌ bib_ia: A lista de dados não pode estar vazia!")
    #2. Verifica se todos os itens são números 
    if not np.issubdtype(arr.dtype, np.number):
        raise TypeError("❌ bib_ia: Todos os itens precisam ser numeros (int ou float)!")
    #3. Verifica se todos os números são iguais
    if arr.min() == arr.max():
        raise ValueError("❌ bib_ia: Todos os valores sao iguais! Nao da pra normalizar!")

def normalizar(dados):
    "Escala os dados para o intervalo [0, 1]."
    #Chamando validação primeiro
    arr = validar_dados(dados)

    #Se passou pela validação, fazemos a conta com segurança
    res = (arr - arr.min()) / (arr.max() - arr.min())

    arr = np.array(dados)
    res = (arr - arr.min()) / (arr.max() - arr.min())
    return res.tolist()