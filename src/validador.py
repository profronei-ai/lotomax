"""Validador de jogos - Verifica conformidade com padrões estatísticos"""

from typing import List
from .motor_estatistico import MotorEstatistico


def validar_jogo_perfeito(jogo: List[int]) -> bool:
    """Valida se um jogo está dentro dos padrões ideais de distribuição"""
    soma = MotorEstatistico.calcular_soma(jogo)
    imp = MotorEstatistico.contar_impares(jogo)
    primos = MotorEstatistico.contar_primos(jogo)
    fibo = MotorEstatistico.contar_fibonacci(jogo)
    mult3 = MotorEstatistico.contar_multiplos_3(jogo)
    moldura = MotorEstatistico.contar_moldura(jogo)

    return (
        180 <= soma <= 210
        and imp in (7, 8)
        and 5 <= primos <= 6
        and 4 <= fibo <= 5
        and 4 <= mult3 <= 5
        and 9 <= moldura <= 10
    )
