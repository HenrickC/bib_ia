import torch
import gc
import numpy as np
import random

def definir_dispositivo():
    """ 
    Detecta o melhor hardware disponível.
    Prioridade: CUDA(Nvidia) > MPS(Apple) > CPU
    """
    if torch.cuda.is_available():
        dispositivo = "cuda"
    elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        dispositivo = "mps"
    else:
        dispositivo = "cpu"
    
    print(f"bib_ia: Rodando em [{dispositivo.upper()}]")
    return torch.device(dispositivo)

def limpar_memoria():
    """
    Limpa o lixo da memória RAM e da memória da GPU.
    Util para rodar entre um treinamento e outro.
    """
    #Limpa o lixo do python(RAM)
    gc.collect()

    #Se tem GPU Nvidia, limpa o cache dela
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    print("Memória Limpa com Sucesso!")

def configurar_semente(semente=42):
    "Trava sementes aleatórias para garantir resultados idênticos em cada rodada"
    random.seed(semente)
    np.random.seed(semente)
    torch.manual_seed(semente)
    torch.cuda.manual_seed_all(semente)

    #Garante que o algoritmo de convolução do pytorch seja deterministico
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

    print(f"Seed {semente} configurada. Os Resultados agora se tornam reproduzíveis.")

