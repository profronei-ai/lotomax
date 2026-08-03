#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LOTOMAX AI v23.0 - Sistema de Análise Preditiva para Lotofácil
Desenvolvido por: profronei-ai
Licença: MIT
"""

import json
import math
import os
import random
import sys
import time
from typing import Dict, List, Set, Tuple

# ==============================================================================
# --- IMPORTAÇÕES E DEFINIÇÕES DE CORES ---
# ==============================================================================

# Definição de cores ANSI para terminal
RESET = "\033[0m"
BOLD = "\033[1m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
CYAN = "\033[36m"
ROXO = "\033[35m"
BRANCO = "\033[37m"
C_BLUE = "\033[94m"
C_MAGENTA = "\033[95m"

# Ativa suporte a cores no prompt de comando do Windows
os.system("")

ARQUIVO_MEMORIA = "dados_lotomax.json"

# ==============================================================================
# --- CONSTANTES DE MATRIZ E CONJUNTOS MATEMÁTICOS ---
# ==============================================================================

IMPARES_MESTRES: List[int] = [1, 3, 5, 7, 9, 11, 13, 15]
SET_PRIMOS: Set[int] = {2, 3, 5, 7, 11, 13, 17, 19, 23}
SET_FIBONACCI: Set[int] = {1, 2, 3, 5, 8, 13, 21}
SET_MULTIPLOS_3: Set[int] = {3, 6, 9, 12, 15, 18, 21, 24}
SET_MOLDURA: Set[int] = {
    1, 2, 3, 4, 5, 6, 10, 11, 15, 16, 20, 21, 22, 23, 24, 25,
}
SET_MIOLO: Set[int] = {7, 8, 9, 12, 13, 14, 17, 18, 19}

BANCO_CONCURSOS_PADRAO: List[List[int]] = [
    [1, 2, 3, 5, 6, 8, 9, 11, 12, 13, 15, 16, 17, 20, 21],
    [1, 2, 4, 6, 7, 9, 10, 12, 14, 15, 18, 19, 21, 23, 25],
    [2, 3, 5, 7, 8, 11, 12, 13, 16, 17, 20, 22, 23, 24, 25],
    [1, 3, 4, 6, 8, 9, 11, 13, 15, 17, 19, 20, 21, 22, 24],
    [1, 2, 3, 6, 7, 8, 9, 11, 12, 17, 19, 21, 23, 24, 25],
    [1, 2, 5, 6, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20, 21],
]

# ==============================================================================
# --- GERENCIAMENTO DE ARQUIVO E PERSISTÊNCIA ---
# ==============================================================================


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
        print(f"{VERMELHO}Erro ao salvar dados: {e}{RESET}")


BANCO_CONCURSOS, cofre_elite = carregar_dados()
lote_atual: List[List[int]] = []


# ==============================================================================
# --- MOTOR ESTATÍSTICO DE COMPARAÇÃO E ANÁLISE ---
# ==============================================================================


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


def limpar_tela():
    """Limpa a tela do terminal"""
    os.system("cls" if os.name == "nt" else "clear")


def conferir_jogo(jogo: List[int]) -> Dict[int, int]:
    """Confere um jogo contra o banco de concursos"""
    premios = {11: 0, 12: 0, 13: 0, 14: 0, 15: 0}
    set_jogo = set(jogo)
    for conc in BANCO_CONCURSOS:
        acertos = len(set_jogo.intersection(set(conc)))
        if acertos in premios:
            premios[acertos] += 1
    return premios


def validar_jogo_perfeito(jogo: List[int]) -> bool:
    """Valida se um jogo está dentro dos padrões ideais"""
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


def otimizar_jogo_para_media(jogo_original: List[int]) -> List[int]:
    """Otimiza um jogo para os padrões ideais"""
    if validar_jogo_perfeito(jogo_original):
        return jogo_original

    base = list(jogo_original)
    fora_jogo = [d for d in range(1, 26) if d not in base]

    for qtd_trocas in range(1, 4):
        for _ in range(3000):
            trocar_saindo = random.sample(base, qtd_trocas)
            trocar_entrando = random.sample(fora_jogo, qtd_trocas)

            candidato = sorted(
                [d for d in base if d not in trocar_saindo] + trocar_entrando
            )
            if validar_jogo_perfeito(candidato):
                return candidato

    for _ in range(5000):
        candidato = sorted(random.sample(range(1, 26), 15))
        if validar_jogo_perfeito(candidato):
            return candidato

    return jogo_original


def analisar_relatorio_tecnico(jogo: List[int], num_index: int):
    """Emite relatório técnico completo de um jogo"""
    soma = MotorEstatistico.calcular_soma(jogo)
    imp = MotorEstatistico.contar_impares(jogo)
    par = 15 - imp
    primos = MotorEstatistico.contar_primos(jogo)
    fibo = MotorEstatistico.contar_fibonacci(jogo)
    mult3 = MotorEstatistico.contar_multiplos_3(jogo)
    moldura = MotorEstatistico.contar_moldura(jogo)
    miolo = 15 - moldura

    dezenas_fmt = " ".join(f"{d:02d}" for d in jogo)

    print(f"\n{CYAN}===================================================={RESET}")
    print(
        f"{AMARELO}{BOLD}📊 RELATÓRIO DE PERFORMANCE DA CAIXA - JOGO #{num_index:02d}{RESET}"
    )
    print(f"{CYAN}===================================================={RESET}")
    print(f"{BRANCO}Dezenas: {BOLD}{dezenas_fmt}{RESET}\n")

    status_soma = (
        f"{VERDE}🟢 DENTRO DA ZONA DE OURO (180-210){RESET}"
        if 180 <= soma <= 210
        else f"{VERMELHO}⚠️ FORA DA FAIXA DE OURO{RESET}"
    )
    print(f"• Soma Total: {BOLD}{soma}{RESET} -> {status_soma}")

    status_paridade = (
        f"{VERDE}🟢 PERFEITO (Padrão 8x7 ou 7x8){RESET}"
        if (imp == 8 and par == 7) or (imp == 7 and par == 8)
        else (
            f"{AMARELO}🟡 ACEITÁVEL (Padrão 9x6 ou 6x9){RESET}"
            if (imp == 9 and par == 6) or (imp == 6 and par == 9)
            else f"{VERMELHO}🔴 RARO/FORA DO PADRÃO{RESET}"
        )
    )
    print(
        f"• Paridade: {BOLD}{imp} Ímpares / {par} Pares{RESET} -> {status_paridade}"
    )

    status_primos = (
        f"{VERDE}🟢 EXCELENTE (Média: 5-6){RESET}"
        if 5 <= primos <= 6
        else f"{AMARELO}🟡 ACEITÁVEL ({primos}){RESET}"
    )
    status_fibo = (
        f"{VERDE}🟢 PERFEITO (Média: 4-5){RESET}"
        if 4 <= fibo <= 5
        else f"{AMARELO}🟡 ACEITÁVEL ({fibo}){RESET}"
    )
    status_mult3 = (
        f"{VERDE}🟢 IDEAL (Média: 4-5){RESET}"
        if 4 <= mult3 <= 5
        else f"{AMARELO}🟡 FORA DA MÉDIA ({mult3}){RESET}"
    )

    print(f"• Primos: {BOLD}{primos}{RESET} -> {status_primos}")
    print(f"• Fibonacci: {BOLD}{fibo}{RESET} -> {status_fibo}")
    print(f"• Múltiplos de 3: {BOLD}{mult3}{RESET} -> {status_mult3}")

    status_moldura = (
        f"{VERDE}🟢 EQUILIBRADO (Média: 9-10 na Moldura){RESET}"
        if 9 <= moldura <= 10
        else f"{AMARELO}🟡 DESVIADO ({moldura} Moldura / {miolo} Miolo){RESET}"
    )
    print(
        f"• Espacial: {BOLD}{moldura} Moldura / {miolo} Miolo{RESET} -> {status_moldura}"
    )


# ==============================================================================
# --- FUNÇÕES DAS OPÇÕES ESPECIAIS (18 e 19) ---
# ==============================================================================


def executar_opcao_18():
    """Opção 18: Analisador de Dezenas Quentes/Frias e Padrões"""
    global lote_atual
    print(f"\n{CYAN}===================================================={RESET}")
    print(
        f"{AMARELO}{BOLD}🔥🧊 OPÇÃO 18 - ANALISADOR DE DEZENAS QUENTES E PADRÕES{RESET}"
    )
    print(f"{CYAN}===================================================={RESET}")

    total_conc = len(BANCO_CONCURSOS)
    if total_conc < 3:
        print(
            f"\n{AMARELO}⚠️ Poucos concursos cadastrados ({total_conc}). Adicione mais na Opção 3.{RESET}"
        )
        return

    print(
        f"{BRANCO}O programa usará o seu banco de concursos cadastrados ({total_conc} no total).{RESET}"
    )
    raw_qtd = input(
        f"{BOLD}Analisar quantos últimos concursos? (Padrão 10 - ou Pressione ENTER): {RESET}"
    ).strip()

    try:
        qtd_analise = int(raw_qtd) if raw_qtd else 10
    except ValueError:
        qtd_analise = 10

    qtd_analise = min(max(1, qtd_analise), total_conc)
    ultimos = BANCO_CONCURSOS[-qtd_analise:]

    freq = {i: 0 for i in range(1, 26)}
    for conc in ultimos:
        for dez in conc:
            freq[dez] += 1

    frequencias_ordenadas = sorted(
        freq.items(), key=lambda x: x[1], reverse=True
    )

    quentes = [d for d, f in frequencias_ordenadas if f >= (qtd_analise * 0.6)]
    atrasadas = [
        d for d, f in frequencias_ordenadas if f <= (qtd_analise * 0.3)
    ]
    neutras = [
        d
        for d, _ in frequencias_ordenadas
        if d not in quentes and d not in atrasadas
    ]

    print(f"\n{CYAN}--- RAIO-X DOS ÚLTIMOS {qtd_analise} CONCURSOS ---{RESET}")
    print(
        f"{VERDE}🔥 QUENTES ({len(quentes)}):{RESET} "
        + (" ".join(f"{d:02d}" for d in quentes) if quentes else "Nenhuma")
    )
    print(
        f"{CYAN}🧊 ATRASADAS ({len(atrasadas)}):{RESET} "
        + (
            " ".join(f"{d:02d}" for d in atrasadas)
            if atrasadas
            else "Nenhuma"
        )
    )
    print(
        f"{AMARELO}⚡ NEUTRAS ({len(neutras)}):{RESET} "
        + (" ".join(f"{d:02d}" for d in neutras) if neutras else "Nenhuma")
    )

    print(f"\n{CYAN}===================================================={RESET}")
    print(f"{BOLD}O QUE VOCÊ DESEJA FAZER AGORA?{RESET}")
    print("1 - 🎲 GERAR JOGOS COM PADRÃO CUSTOMIZADO")
    print("2 - ✍️ DIGITAR UM JOGO PRÓPRIO E CONFERIR PADRÕES")
    print("3 - 🚪 Voltar ao Menu Principal")

    sub_opt18 = input(f"\n{BOLD}Opção (1-3): {RESET}").strip()

    if sub_opt18 == "1":
        print(f"\n{CYAN}--- CONFIGURAÇÃO DO PADRÃO DOS JOGOS ---{RESET}")
        try:
            qtd_gen = int(
                input(f"{BOLD}1. Quantos jogos deseja gerar no lote? {RESET}")
            )
            qtd_imp_input = input(
                f"{BOLD}2. Digite a quantidade de ÍMPARES desejada (ou ENTER para 8): {RESET}"
            ).strip()
            qtd_imp = int(qtd_imp_input) if qtd_imp_input else 8

            lin_input = input(
                f"{BOLD}3. Digite o Padrão de Linhas (ex: 3 3 3 3 3 ou ENTER para ignorar): {RESET}"
            ).strip()

            padrao_linha = None
            if lin_input:
                try:
                    padrao_linha = sorted(
                        list(map(int, lin_input.split())), reverse=True
                    )
                    if sum(padrao_linha) != 15 or len(padrao_linha) != 5:
                        print(
                            f"{AMARELO}⚠️ Padrão de linha inválido. Desativando filtro.{RESET}"
                        )
                        padrao_linha = None
                except ValueError:
                    padrao_linha = None

            novos_jogos = []
            pool = list(range(1, 26))
            tentativas = 0

            print(
                f"\n{AMARELO}⏳ Processando combinações conforme solicitação...{RESET}"
            )

            while len(novos_jogos) < qtd_gen and tentativas < 100000:
                tentativas += 1
                cand = sorted(random.sample(pool, 15))

                if MotorEstatistico.contar_impares(cand) != qtd_imp:
                    continue

                if padrao_linha:
                    p_lin = MotorEstatistico.extrair_padrao_linhas(cand)
                    if p_lin != padrao_linha:
                        continue

                if cand not in novos_jogos:
                    novos_jogos.append(cand)

            if novos_jogos:
                lote_atual.extend(novos_jogos)
                print(
                    f"\n{VERDE}✅ SUCESSO! {len(novos_jogos)} jogos gerados e salvos no LOTE!{RESET}"
                )
            else:
                print(
                    f"\n{VERMELHO}❌ Não foi possível encontrar combinações com esse filtro.{RESET}"
                )
        except ValueError:
            print(f"\n{VERMELHO}❌ Entrada inválida.{RESET}")

    elif sub_opt18 == "2":
        entrada = input(
            f"{BOLD}Digite as 15 dezenas do jogo separadas por espaço: {RESET}"
        )
        try:
            jogo = sorted(list(map(int, entrada.split())))
            if len(jogo) == 15 and len(set(jogo)) == 15:
                analisar_relatorio_tecnico(jogo, 1)
            else:
                print(
                    f"\n{VERMELHO}❌ Insira exatamente 15 dezenas válidas.{RESET}"
                )
        except ValueError:
            print(f"\n{VERMELHO}❌ Formato inválido.{RESET}")


def executar_opcao_19():
    """Opção 19: Gerador Quântico"""
    global lote_atual
    print(f"\n{CYAN}===================================================={RESET}")
    print(
        f"{CYAN}{BOLD}📐🌡️ OPÇÃO 19 - GERADOR QUÂNTICO (TRIÂNGULOS + FLUXO){RESET}"
    )
    print(f"{CYAN}===================================================={RESET}")

    try:
        raw_qtd = input(
            f"{BOLD}Quantos jogos de alta engenharia deseja gerar? (Padrão 5): {RESET}"
        ).strip()
        qtd_gen = int(raw_qtd) if raw_qtd else 5

        estaveis = [1, 2, 3, 7, 10, 11, 13, 20, 24]
        bimodais = [4, 5, 8, 14, 18, 15, 25]
        frias = [6, 9, 12, 16, 17, 19, 21, 22, 23]

        novos_jogos = []
        tentativas = 0

        print(
            f"\n{AMARELO}⏳ Processando fluxo de matriz quântica...{RESET}"
        )

        while len(novos_jogos) < qtd_gen and tentativas < 150000:
            tentativas += 1
            p_estaveis = random.sample(estaveis, random.choice([8, 9]))
            p_bimodais = random.sample(bimodais, random.choice([4, 5]))
            p_frias = random.sample(frias, random.choice([1, 2]))

            cand = sorted(list(set(p_estaveis + p_bimodais + p_frias)))

            if len(cand) != 15:
                continue

            if validar_jogo_perfeito(cand) and cand not in novos_jogos:
                novos_jogos.append(cand)

        if novos_jogos:
            lote_atual.extend(novos_jogos)
            print(
                f"\n{VERDE}✅ SUCESSO! {len(novos_jogos)} jogo(s) Quântico(s) gerado(s)!{RESET}"
            )
            for i, j in enumerate(novos_jogos, 1):
                j_fmt = " ".join(f"{num:02d}" for num in j)
                s = MotorEstatistico.calcular_soma(j)
                m = MotorEstatistico.contar_moldura(j)
                p = MotorEstatistico.contar_primos(j)
                print(
                    f"{CYAN} Jogo Quântico #{i:02d}:{RESET} {j_fmt} | Soma:{s} Moldura:{m} Primos:{p}"
                )
        else:
            print(
                f"\n{VERMELHO}❌ Nenhuma combinação quântica gerada com as restrições informadas.{RESET}"
            )
    except Exception as e:
        print(f"{VERMELHO}❌ Erro na execução: {e}{RESET}")


# ==============================================================================
# --- MENU PRINCIPAL ---
# ==============================================================================


def exibir_menu():
    """Exibe o menu principal"""
    limpar_tela()
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(
        f"{AMARELO}{BOLD}   LOTOMAX AI v23.0 - GARIMPO DE ELITE E ANALISADOR{RESET}"
    )
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(f"{VERDE}1.  🎲 Gerar Lote de Jogos Aleatórios{RESET}")
    print(f"{AMARELO}2.  📊 DIAGNÓSTICO COMPLETO DO LOTE{RESET}")
    print(f"{CYAN}3.  ⚙️ GERENCIAR/COLAR BANCO DE CONCURSOS{RESET}")
    print(f"{CYAN}4.  🧪 CONFERIR JOGOS PREMIADOS{RESET}")
    print(f"{CYAN}5.  📥 COLAR SEUS JOGOS PRÓPRIOS{RESET}")
    print(f"{AMARELO}6.  🔍 RAIO-X ESTATÍSTICO COMPLETO{RESET}")
    print(f"{AMARELO}7.  🎯 SCORE PREDITIVO DO LOTE{RESET}")
    print(f"{CYAN}8.  📝 DIGITAR JOGO PARA TESTAR{RESET}")
    print(f"{VERDE}9.  ⚡ GERAR JOGOS COM 8 ÍMPARES MESTRES{RESET}")
    print(
        f"{VERDE}10. 🧮 MATRIZ PREDITIVA (FIXAS E EXCLUÍDAS){RESET}"
    )
    print(
        f"{CYAN}11. 📚 VER BANCO DE CONCURSOS ({len(BANCO_CONCURSOS)} SALVOS){RESET}"
    )
    print(
        f"{ROXO}{BOLD}12. 🚀 ELITE (EXTRAIR MELHORES JOGOS){RESET}"
    )
    print(
        f"{AMARELO}{BOLD}14. 🏆 COFRE DE ELITE [{len(cofre_elite)} SALVOS]{RESET}"
    )
    print(
        f"{VERDE}{BOLD}15. 🔬 ANALISAR VÁRIOS JOGOS{RESET}"
    )
    print(
        f"{ROXO}{BOLD}17. 🛠️ OTIMIZADOR INTELIGENTE{RESET}"
    )
    print(
        f"{AMARELO}{BOLD}18. 🔥🧊 ANALISADOR DE QUENTES E PADRÕES{RESET}"
    )
    print(
        f"{CYAN}{BOLD}19. 📐🌡️ GERADOR QUÂNTICO{RESET}"
    )
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(f"{VERMELHO}{BOLD}20. 🚪 SAIR DO SISTEMA{RESET}")
    print(f"{CYAN}{BOLD}===================================================={RESET}")


# ==============================================================================
# --- LOOP PRINCIPAL DO PROGRAMA ---
# ==============================================================================


def main():
    """Função principal do programa"""
    global BANCO_CONCURSOS, cofre_elite, lote_atual

    while True:
        exibir_menu()
        opcao = input(f"\n{BOLD}Escolha uma opção (1-20): {RESET}").strip()

        if opcao == "1":
            try:
                qtd = int(
                    input(f"\n{CYAN}Quantos jogos deseja gerar? {RESET}")
                )
                lote_atual.clear()
                adicionados_cofre = 0

                print(
                    f"\n{AMARELO}⏳ Gerando {qtd} jogos e garimpando acertos...{RESET}"
                )

                for _ in range(qtd):
                    jogo = sorted(random.sample(range(1, 26), 15))
                    lote_atual.append(jogo)

                    res = conferir_jogo(jogo)

                    if (
                        res[13] > 0 or res[14] > 0 or res[15] > 0
                    ) and jogo not in cofre_elite:
                        cofre_elite.append(jogo)
                        adicionados_cofre += 1

                salvar_dados(BANCO_CONCURSOS, cofre_elite)

                print(
                    f"\n{VERDE}✅ {qtd} jogos gerados e salvos no LOTE!{RESET}"
                )
                if adicionados_cofre > 0:
                    print(
                        f"{AMARELO}🏆 {adicionados_cofre} jogo(s) foram para o COFRE DE ELITE!{RESET}"
                    )

            except ValueError:
                print(f"\n{VERMELHO}❌ Digite um número válido!{RESET}")
            input(f"\n{AMARELO}Pressione ENTER para continuar...{RESET}")

        elif opcao == "2":
            print(f"\n{CYAN}--- DIAGNÓSTICO DO LOTE ---{RESET}")
            if not lote_atual:
                print(f"{AMARELO}⚠️ Lote vazio!{RESET}")
            else:
                for idx, jogo in enumerate(lote_atual, 1):
                    res = conferir_jogo(jogo)
                    dezenas_fmt = " ".join(f"{d:02d}" for d in jogo)
                    print(
                        f"Jogo #{idx:02d}: {dezenas_fmt} | 13pt:{res[13]} 14pt:{res[14]} 15pt:{res[15]}"
                    )
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "3":
            print(
                f"\n{CYAN}--- GERENCIAR BANCO DE CONCURSOS ---{RESET}"
            )
            print(
                f"Total atual: {VERDE}{len(BANCO_CONCURSOS)}{RESET} concursos."
            )
            print("\n1 - Colar novos concursos\n2 - Limpar banco\n3 - Voltar")

            sub_opt = input(f"\n{BOLD}Opção: {RESET}").strip()

            if sub_opt == "1":
                print(f"\n{AMARELO}Cole os concursos (1 por linha). Digite FIM para encerrar:\n{RESET}")
                adicionados = 0
                while True:
                    linha = input().strip()
                    if linha.upper() == "FIM":
                        break
                    if not linha:
                        continue
                    try:
                        nums = list(map(int, linha.split()))
                        if (
                            len(nums) == 15
                            and all(1 <= x <= 25 for x in nums)
                            and len(set(nums)) == 15
                        ):
                            BANCO_CONCURSOS.append(sorted(nums))
                            adicionados += 1
                        else:
                            print(
                                f"{VERMELHO}⚠️ Linha ignorada{RESET}"
                            )
                    except ValueError:
                        print(
                            f"{VERMELHO}⚠️ Linha ignorada{RESET}"
                        )

                salvar_dados(BANCO_CONCURSOS, cofre_elite)
                print(
                    f"\n{VERDE}✅ {adicionados} concurso(s) adicionado(s)!{RESET}"
                )

            elif sub_opt == "2":
                conf = (
                    input(
                        f"{VERMELHO}Apagar TODOS os {len(BANCO_CONCURSOS)} concursos? (S/N): {RESET}"
                    )
                    .strip()
                    .upper()
                )
                if conf == "S":
                    BANCO_CONCURSOS.clear()
                    salvar_dados(BANCO_CONCURSOS, cofre_elite)
                    print(
                        f"\n{VERDE}✅ Banco zerado!{RESET}"
                    )

            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "4":
            print(f"\n{CYAN}--- CONFERÊNCIA SIMPLES ---{RESET}")
            if not lote_atual:
                print(f"{AMARELO}⚠️ Lote vazio.{RESET}")
            else:
                premiados = 0
                for idx, jogo in enumerate(lote_atual, 1):
                    res = conferir_jogo(jogo)
                    tot = sum(res.values())
                    if tot > 0:
                        premiados += 1
                        print(
                            f"Jogo #{idx:02d}: {' '.join(f'{d:02d}' for d in jogo)} -> {VERDE}{tot}x premiado{RESET}"
                        )
                print(
                    f"\nTotal premiado: {premiados}/{len(lote_atual)}"
                )
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "5":
            print(f"\n{CYAN}--- INSERIR JOGOS ---{RESET}")
            print("Digite os números por linha. (Digite FIM para encerrar)")
            lote_atual.clear()
            while True:
                entrada = input(f"Jogo #{len(lote_atual)+1}: ").strip()
                if entrada.upper() == "FIM":
                    break
                try:
                    nums = list(map(int, entrada.split()))
                    if len(nums) == 15:
                        lote_atual.append(sorted(nums))
                    else:
                        print(f"{AMARELO}⚠️ Precisa de 15 números.{RESET}")
                except ValueError:
                    print(f"{AMARELO}⚠️ Digite apenas números.{RESET}")
            print(f"\n{VERDE}✅ {len(lote_atual)} jogos inseridos!{RESET}")
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "6":
            print(f"\n{CYAN}--- RAIO-X ESTATÍSTICO ---{RESET}")
            if not lote_atual:
                print(f"{AMARELO}⚠️ Lote vazio.{RESET}")
            else:
                for idx, jg in enumerate(lote_atual, 1):
                    analisar_relatorio_tecnico(jg, idx)
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "7":
            print(f"\n{CYAN}--- SCORE PREDITIVO ---{RESET}")
            if not lote_atual:
                print(f"{AMARELO}⚠️ Lote vazio.{RESET}")
            else:
                for idx, jogo in enumerate(lote_atual, 1):
                    score, alertas = MotorEstatistico.gerar_score_preditivo(jogo)
                    status_txt = "🔥 ALTO" if score >= 75 else "⚠️ REGULAR"
                    alertas_txt = (
                        f" ({', '.join(alertas)})" if alertas else ""
                    )
                    print(
                        f"Jogo #{idx:02d}: Score: {VERDE}{score}%{RESET} [{status_txt}]{alertas_txt}"
                    )
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "8":
            print(f"\n{CYAN}--- TESTE AVULSO ---{RESET}")
            entrada = input("Digite 15 dezenas: ")
            try:
                nums = sorted(list(map(int, entrada.split())))
                if len(nums) == 15:
                    res = conferir_jogo(nums)
                    print(
                        f"\n11pt: {res[11]}x | 12pt: {res[12]}x | 13pt: {res[13]}x | 14pt: {res[14]}x | 15pt: {res[15]}x"
                    )
                else:
                    print(f"{VERMELHO}❌ Insira 15 dezenas.{RESET}")
            except ValueError:
                print(f"{VERMELHO}❌ Entrada inválida.{RESET}")
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "9":
            print(f"\n{CYAN}--- GERADOR ÍMPARES MESTRES ---{RESET}")
            try:
                qtd = int(input("Quantos jogos? "))
                pares_disponiveis = [i for i in range(1, 26) if i % 2 == 0]
                lote_atual.clear()
                for _ in range(qtd):
                    pares = random.sample(pares_disponiveis, 7)
                    jogo = sorted(IMPARES_MESTRES + pares)
                    lote_atual.append(jogo)
                print(
                    f"\n{VERDE}✅ {qtd} jogos gerados!{RESET}"
                )
            except ValueError:
                print(f"\n{VERMELHO}❌ Número inválido.{RESET}")
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "10":
            print(f"\n{CYAN}--- MATRIZ PREDITIVA ---{RESET}")
            try:
                qtd_jogos = int(
                    input(f"{BOLD}Quantos jogos? {RESET}")
                )
                fixas_in = input("Dezenas Fixas (ex: 01 05 10) ou ENTER: ")
                excl_in = input(
                    "Dezenas Excluídas (ex: 02 08 20) ou ENTER: "
                )

                fixas = (
                    set(map(int, fixas_in.split()))
                    if fixas_in.strip()
                    else set()
                )
                excl = (
                    set(map(int, excl_in.split()))
                    if excl_in.strip()
                    else set()
                )

                disponiveis = [
                    d
                    for d in range(1, 26)
                    if d not in fixas and d not in excl
                ]

                if len(fixas) + len(disponiveis) >= 15:
                    lote_atual.clear()
                    qtd_faltante = 15 - len(fixas)

                    for _ in range(qtd_jogos):
                        combinacao = random.sample(
                            disponiveis, qtd_faltante
                        )
                        jogo = sorted(list(fixas) + combinacao)
                        lote_atual.append(jogo)

                    print(
                        f"\n{VERDE}✅ {qtd_jogos} jogos gerados!{RESET}"
                    )
                else:
                    print(
                        f"\n{VERMELHO}❌ Impossível gerar 15 dezenas.{RESET}"
                    )
            except Exception as e:
                print(f"\n{VERMELHO}❌ Erro: {e}{RESET}")
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "11":
            print(
                f"\n{CYAN}--- BANCO DE CONCURSOS ({len(BANCO_CONCURSOS)}) ---{RESET}"
            )
            for idx, conc in enumerate(BANCO_CONCURSOS, 1):
                print(f"Concurso {idx:02d}: {' '.join(f'{d:02d}' for d in conc)}")
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "12":
            print(f"\n{CYAN}--- GARIMPO DE ELITE ---{RESET}")
            try:
                qtd_dezenas_universo = int(
                    input(
                        f"{BOLD}Universo de dezenas? (18-21): {RESET}"
                    )
                )

                if 18 <= qtd_dezenas_universo <= 21:
                    qtd_jogos = int(
                        input(
                            f"{BOLD}Quantos jogos? {RESET}"
                        )
                    )

                    entrada_universo = input(
                        f"\n{BOLD}Digite as {qtd_dezenas_universo} dezenas: {RESET}"
                    )
                    nums_universo = list(map(int, entrada_universo.split()))

                    if (
                        len(nums_universo) == qtd_dezenas_universo
                        and all(1 <= x <= 25 for x in nums_universo)
                        and len(set(nums_universo)) == qtd_dezenas_universo
                    ):

                        universo = sorted(nums_universo)
                        fmt_universo = " ".join(f"{d:02d}" for d in universo)

                        print(
                            f"\n{AMARELO}Universo: {fmt_universo}{RESET}"
                        )
                        print(
                            f"{AMARELO}Garimpando...{RESET}"
                        )

                        adicionados = 0
                        lote_atual.clear()

                        for _ in range(qtd_jogos):
                            jogo = sorted(
                                random.sample(universo, 15)
                            )
                            res = conferir_jogo(jogo)

                            if jogo not in lote_atual:
                                lote_atual.append(jogo)

                            if (
                                res[13] > 0
                                or res[14] > 0
                                or res[15] > 0
                            ) and jogo not in cofre_elite:
                                cofre_elite.append(jogo)
                                adicionados += 1

                        salvar_dados(BANCO_CONCURSOS, cofre_elite)
                        print(
                            f"\n{VERDE}✅ {len(lote_atual)} gerados, {adicionados} no Cofre!{RESET}"
                        )

                    else:
                        print(
                            f"\n{VERMELHO}❌ Dezenas inválidas!{RESET}"
                        )
                else:
                    print(
                        f"\n{VERMELHO}❌ Escolha entre 18 e 21.{RESET}"
                    )

            except ValueError:
                print(f"\n{VERMELHO}❌ Números inválidos.{RESET}")

            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "14":
            print(f"\n{CYAN}===== COFRE DE ELITE ======{RESET}")

            if not cofre_elite:
                print(
                    f"\n{AMARELO}⚠️ Nenhum jogo no Cofre.{RESET}"
                )
                input(f"\n{AMARELO}Pressione ENTER...{RESET}")
            else:
                for idx, jogo in enumerate(cofre_elite, 1):
                    res = conferir_jogo(jogo)
                    p13, p14, p15 = res[13], res[14], res[15]
                    dezenas_fmt = " ".join(f"{d:02d}" for d in jogo)

                    premios_txt = []
                    if p15 > 0:
                        premios_txt.append(f"{AMARELO}15pt: {p15}x{RESET}")
                    if p14 > 0:
                        premios_txt.append(f"{BRANCO}14pt: {p14}x{RESET}")
                    if p13 > 0:
                        premios_txt.append(f"{CYAN}13pt: {p13}x{RESET}")

                    print(
                        f"Jogo [{idx:03d}]: {dezenas_fmt} | {' | '.join(premios_txt)}"
                    )

                print(
                    f"\n{VERDE}✅ Total: {len(cofre_elite)}{RESET}"
                )
                print("\n1 - Voltar\n2 - Apagar Cofre")

                sub_cofre = input(
                    f"\n{BOLD}Opção: {RESET}"
                ).strip()
                if sub_cofre == "2":
                    conf = (
                        input(
                            f"{VERMELHO}Tem certeza? (S/N): {RESET}"
                        )
                        .strip()
                        .upper()
                    )
                    if conf.startswith("S"):
                        cofre_elite.clear()
                        salvar_dados(BANCO_CONCURSOS, cofre_elite)
                        print(
                            f"\n{VERDE}✅ Cofre zerado!{RESET}"
                        )
                input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "15":
            print(f"\n{CYAN}===== ANALISADOR DE JOGOS ====={RESET}")
            print(
                f"{AMARELO}Cole os jogos (15 dezenas por linha). Digite FIM:\n{RESET}"
            )

            jogos_analisar = []
            c = 1
            while True:
                linha = input(f"Jogo #{c:02d}: ").strip()
                if linha.upper() == "FIM":
                    break
                if not linha:
                    continue
                try:
                    nums = sorted(list(map(int, linha.split())))
                    if (
                        len(nums) == 15
                        and all(1 <= x <= 25 for x in nums)
                        and len(set(nums)) == 15
                    ):
                        jogos_analisar.append(nums)
                        c += 1
                    else:
                        print(
                            f"{VERMELHO}⚠️ Jogo ignorado.{RESET}"
                        )
                except ValueError:
                    print(
                        f"{VERMELHO}⚠️ Linha ignorada.{RESET}"
                    )

            if not jogos_analisar:
                print(
                    f"\n{AMARELO}Nenhum jogo inserido.{RESET}"
                )
            else:
                for idx, jg in enumerate(jogos_analisar, 1):
                    analisar_relatorio_tecnico(jg, idx)

            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "17":
            print(f"\n{CYAN}===== OTIMIZADOR INTELIGENTE ====={RESET}")
            print(
                f"{AMARELO}Cole seus jogos (15 dezenas cada). Digite FIM:\n{RESET}"
            )

            jogos_inseridos = []
            c = 1
            while True:
                linha = input().strip()
                if linha.upper() == "FIM":
                    break
                if not linha:
                    continue
                try:
                    nums = sorted(list(map(int, linha.split())))
                    if (
                        len(nums) == 15
                        and all(1 <= x <= 25 for x in nums)
                        and len(set(nums)) == 15
                    ):
                        jogos_inseridos.append(nums)
                        c += 1
                    else:
                        print(
                            f"{VERMELHO}⚠️ Linha ignorada.{RESET}"
                        )
                except ValueError:
                    print(
                        f"{VERMELHO}⚠️ Linha ignorada.{RESET}"
                    )

            if not jogos_inseridos:
                print(f"\n{AMARELO}Nenhum jogo fornecido.{RESET}")
            else:
                print(
                    f"\n{VERDE}✅ {len(jogos_inseridos)} jogo(s) carregado(s)!{RESET}"
                )
                print(
                    f"\n{AMARELO}>>> DIAGNÓSTICO DOS ORIGINAIS <<<{RESET}"
                )

                jogos_com_defeito = 0
                for idx, jg in enumerate(jogos_inseridos, 1):
                    analisar_relatorio_tecnico(jg, idx)
                    if not validar_jogo_perfeito(jg):
                        jogos_com_defeito += 1

                if jogos_com_defeito == 0:
                    print(
                        f"\n{VERDE}🎉 TODOS JÁ ESTÃO PERFEITOS!{RESET}"
                    )
                    lote_atual = jogos_inseridos
                else:
                    print(
                        f"\n{AMARELO}⚠️ {jogos_com_defeito} jogo(s) fora da média.{RESET}"
                    )
                    resp = (
                        input(
                            f"\n{BOLD}{CYAN}Corrigir automaticamente? (S/N): {RESET}"
                        )
                        .strip()
                        .upper()
                    )

                    if resp.startswith("S"):
                        jogos_finais = []
                        print(
                            f"\n{VERDE}===== RELATÓRIO DE JOGOS OTIMIZADOS ====={RESET}"
                        )

                        for idx, jg in enumerate(jogos_inseridos, 1):
                            jg_otimizado = otimizar_jogo_para_media(jg)
                            jogos_finais.append(jg_otimizado)
                            analisar_relatorio_tecnico(
                                jg_otimizado, idx
                            )

                            saindo = [
                                d for d in jg if d not in jg_otimizado
                            ]
                            entrando = [
                                d
                                for d in jg_otimizado
                                if d not in jg
                            ]

                            if saindo:
                                print(
                                    f"  └─ 🔄 Removidos [{VERMELHO}{' '.join(f'{d:02d}' for d in saindo)}{RESET}] Inseridos [{VERDE}{' '.join(f'{d:02d}' for d in entrando)}{RESET}]"
                                )
                            else:
                                print(
                                    f"  └─ 🟢 Já estava perfeito."
                                )

                        lote_atual = jogos_finais
                        print(
                            f"\n{VERDE}✅ {len(jogos_finais)} jogos salvos no LOTE!{RESET}"
                        )
                    else:
                        lote_atual = jogos_inseridos
                        print(
                            f"\n{AMARELO}Mantendo os originais.{RESET}"
                        )

            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "18":
            executar_opcao_18()
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "19":
            executar_opcao_19()
            input(f"\n{AMARELO}Pressione ENTER...{RESET}")

        elif opcao == "20":
            salvar_dados(BANCO_CONCURSOS, cofre_elite)
            print(
                f"\n{VERMELHO}Saindo do LOTOMAX AI v23.0... Até logo!{RESET}"
            )
            sys.exit(0)

        else:
            print(f"\n{VERMELHO}❌ Opção inválida!{RESET}")
            time.sleep(1)


if __name__ == "__main__":
    main()
