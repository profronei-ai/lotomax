"""Motor Estatístico - Cálculos e análises matemáticas"""

from typing import List, Tuple, Set

# Conjuntos de dezenas especiais
IMPARES_MESTRES: List[int] = [1, 3, 5, 7, 9, 11, 13, 15]
SET_PRIMOS: Set[int] = {2, 3, 5, 7, 11, 13, 17, 19, 23}
SET_FIBONACCI: Set[int] = {1, 2, 3, 5, 8, 13, 21}
SET_MULTIPLOS_3: Set[int] = {3, 6, 9, 12, 15, 18, 21, 24}
SET_MOLDURA: Set[int] = {1, 2, 3, 4, 5, 6, 10, 11, 15, 16, 20, 21, 22, 23, 24, 25}
SET_MIOLO: Set[int] = {7, 8, 9, 12, 13, 14, 17, 18, 19}


class MotorEstatistico:
    """Motor de cálculos estatísticos para análise de jogos"""

    @staticmethod
    def calcular_soma(jogo: List[int]) -> int:
        """Calcula a soma total das dezenas"""
        return sum(jogo)

    @staticmethod
    def contar_impares(jogo: List[int]) -> int:
        """Conta quantas dezenas ímpares o jogo tem"""
        return sum(1 for d in jogo if d % 2 != 0)

    @staticmethod
    def contar_moldura(jogo: List[int]) -> int:
        """Conta dezenas na moldura do volante"""
        return len(set(jogo).intersection(SET_MOLDURA))

    @staticmethod
    def contar_primos(jogo: List[int]) -> int:
        """Conta dezenas primas no jogo"""
        return len(set(jogo).intersection(SET_PRIMOS))

    @staticmethod
    def contar_fibonacci(jogo: List[int]) -> int:
        """Conta dezenas da sequência Fibonacci"""
        return len(set(jogo).intersection(SET_FIBONACCI))

    @staticmethod
    def contar_multiplos_3(jogo: List[int]) -> int:
        """Conta dezenas que são múltiplos de 3"""
        return len(set(jogo).intersection(SET_MULTIPLOS_3))

    @staticmethod
    def extrair_padrao_linhas(jogo: List[int]) -> List[int]:
        """Extrai o padrão de distribuição nas 5 linhas"""
        linhas = [0, 0, 0, 0, 0]
        for d in jogo:
            linhas[(d - 1) // 5] += 1
        return sorted(linhas, reverse=True)

    @staticmethod
    def extrair_padrao_colunas(jogo: List[int]) -> List[int]:
        """Extrai o padrão de distribuição nas 5 colunas"""
        colunas = [0, 0, 0, 0, 0]
        for d in jogo:
            colunas[(d - 1) % 5] += 1
        return sorted(colunas, reverse=True)

    @classmethod
    def gerar_score_preditivo(cls, jogo: List[int]) -> Tuple[int, List[str]]:
        """Gera um score preditivo (0-100) baseado na conformidade estatística"""
        score = 100
        alertas = []

        soma = cls.calcular_soma(jogo)
        imp = cls.contar_impares(jogo)
        moldura = cls.contar_moldura(jogo)
        primos = cls.contar_primos(jogo)

        if not (170 <= soma <= 220):
            score -= 25
            alertas.append(f"Soma fora do padrão ({soma})")

        if imp not in (7, 8, 9):
            score -= 20
            alertas.append(f"Paridade desequilibrada ({imp} Ímpares)")

        if moldura not in (9, 10):
            score -= 20
            alertas.append(f"Moldura fora da média ({moldura})")

        if primos not in (5, 6, 7):
            score -= 15
            alertas.append(f"Primos desalinhados ({primos})")

        return max(0, score), alertas
