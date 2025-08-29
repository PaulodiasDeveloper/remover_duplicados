import os
import hashlib

def hash_arquivo(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def remover_duplicados(pasta):
    vistos, removidos = set(), 0
    for raiz, _, arquivos in os.walk(pasta):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            try:
                if (h := hash_arquivo(caminho)) in vistos:
                    os.remove(caminho)
                    print(f"Duplicado removido: {caminho}")
                    removidos += 1
                else:
                    vistos.add(h)
            except Exception as e:
                print(f"Erro em {caminho}: {e}")
    print(f"\nTotal de arquivos duplicados removidos: {removidos}")

# Obter caminho da pasta Downloads corretamente conforme o sistema operacional
from pathlib import Path
downloads_path = str(Path.home() / "Downloads")  # padrão para Linux, macOS e Windows

remover_duplicados(downloads_path)
