"""Gerenciador de persistência de dados"""

import json
import os
from typing import Tuple, List

ARQUIVO_MEMORIA = "dados_lotomax.json"

# Banco padrão mínimo
BANCO_CONCURSOS_PADRAO: List[List[int]] = [
    [1, 2, 3, 5, 6, 8, 9, 11, 12, 13, 15, 16, 17, 20, 21],
    [1, 2, 4, 6, 7, 9, 10, 12, 14, 15, 18, 19, 21, 23, 25],
    [2, 3, 5, 7, 8, 11, 12, 13, 16, 17, 20, 22, 23, 24, 25],
    [1, 3, 4, 6, 8, 9, 11, 13, 15, 17, 19, 20, 21, 22, 24],
    [1, 2, 3, 6, 7, 8, 9, 11, 12, 17, 19, 21, 23, 24, 25],
    [1, 2, 5, 6, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20, 21],
]


def carregar_dados() -> Tuple[List[List[int]], List[List[int]]]:
    """Carrega dados salvos do arquivo JSON"""
    if os.path.exists(ARQUIVO_MEMORIA):
        try:
            with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
                dados = json.load(f)
                return dados.get("banco", BANCO_CONCURSOS_PADRAO), dados.get(
                    "cofre", []
                )
        except Exception:
            return BANCO_CONCURSOS_PADRAO, []
    return BANCO_CONCURSOS_PADRAO, []


def salvar_dados(banco: List[List[int]], cofre: List[List[int]]):
    """Salva dados no arquivo JSON"""
    try:
        dados = {"banco": banco, "cofre": cofre}
        with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"\033[31mErro ao salvar dados: {e}\033[0m")
