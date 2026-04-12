import bib_ia
import os

# 1. Criar um arquivo de teste via código (opcional, caso não queira criar na mão)
nome_arquivo = "dados_teste.txt"
with open(nome_arquivo, "w") as f:
    f.write("10\n20\n30\n40\n50")

print(f"--- Iniciando Teste de Robustez ---")

try:
    # TESTE 1: Carregar e Normalizar (O fluxo perfeito)
    print("\n[Teste 1] Carregando e Normalizando:")
    dados = bib_ia.carregar_dados(nome_arquivo)
    print(f"✅ Dados Brutos: {dados}")
    
    dados_norm = bib_ia.normalizar(dados)
    print(f"✅ Dados Normalizados: {dados_norm}")

    # TESTE 2: Arquivo inexistente (Testando sua segurança)
    print("\n[Teste 2] Testando erro de arquivo inexistente:")
    bib_ia.carregar_dados("arquivo_que_nao_existe.txt")

except FileNotFoundError as e:
    print(f"✅ O sistema de segurança barrou o erro corretamente: {e}")
except Exception as e:
    print(f"❌ Ocorreu um erro inesperado: {e}")

# Limpeza: remove o arquivo de teste após terminar
if os.path.exists(nome_arquivo):
    os.remove(nome_arquivo)