#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎭 JOKE GENERATOR - Random Joke API Integration
Integrated with LOTOMAX AI System
Uses free joke APIs (no authentication required)
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from typing import Dict, List, Optional

# ==============================================================================
# --- DEFINIÇÃO DE CORES ANSI ---
# ==============================================================================

RESET = "\033[0m"
BOLD = "\033[1m"
VERMELHO = "\033[31m"
VERDE = "\033[32m"
AMARELO = "\033[33m"
CYAN = "\033[36m"
ROXO = "\033[35m"
BRANCO = "\033[37m"

# Ativa suporte a cores no Windows
os.system("")

# ==============================================================================
# --- CONFIGURAÇÃO DE APIs DE PIADAS ---
# ==============================================================================

JOKE_APIS = {
    "official_joke_api": {
        "url": "https://official-joke-api.appspot.com/random_joke",
        "parser": "parse_official_joke_api",
        "description": "Official Joke API - Curated jokes"
    },
    "jokeapi": {
        "url": "https://v2.jokeapi.dev/joke/Any?type=single",
        "parser": "parse_jokeapi",
        "description": "JokeAPI - Mix of jokes and programming humor"
    },
    "uselessfacts": {
        "url": "https://uselessfacts.jsexample.com/random.json",
        "parser": "parse_useless_facts",
        "description": "Useless Facts API - Fun and random facts"
    }
}

# ==============================================================================
# --- FUNÇÕES DE UTILIDADE ---
# ==============================================================================


def limpar_tela():
    """Limpa a tela do terminal"""
    os.system("cls" if os.name == "nt" else "clear")


def fazer_requisicao(url: str, timeout: int = 5) -> Optional[Dict]:
    """
    Faz uma requisição HTTP para obter dados JSON
    
    Args:
        url: URL da API
        timeout: Tempo máximo de espera em segundos
        
    Returns:
        Dict com os dados JSON ou None se falhar
    """
    try:
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'LOTOMAX-JokeGenerator/1.0'}
        )
        with urllib.request.urlopen(req, timeout=timeout) as response:
            dados = json.loads(response.read().decode('utf-8'))
            return dados
    except urllib.error.URLError as e:
        print(f"{VERMELHO}❌ Erro de conexão: {e.reason}{RESET}")
        return None
    except json.JSONDecodeError:
        print(f"{VERMELHO}❌ Erro ao processar JSON{RESET}")
        return None
    except Exception as e:
        print(f"{VERMELHO}❌ Erro inesperado: {e}{RESET}")
        return None


def parse_official_joke_api(dados: Dict) -> str:
    """Processa resposta da Official Joke API"""
    if "setup" in dados and "punchline" in dados:
        return f"{dados['setup']}\n\n{AMARELO}→ {dados['punchline']}{RESET}"
    return "Piada não processada corretamente"


def parse_jokeapi(dados: Dict) -> str:
    """Processa resposta da JokeAPI"""
    if "joke" in dados:
        return dados["joke"]
    elif "setup" in dados and "delivery" in dados:
        return f"{dados['setup']}\n\n{AMARELO}→ {dados['delivery']}{RESET}"
    return "Piada não processada corretamente"


def parse_useless_facts(dados: Dict) -> str:
    """Processa resposta da Useless Facts API"""
    if "text" in dados:
        return f"{CYAN}📚 Fato Aleatório:{RESET} {dados['text']}"
    return "Fato não processado corretamente"


# ==============================================================================
# --- GERADORES DE PIADAS ---
# ==============================================================================


def obter_piada_oficial() -> Optional[str]:
    """Obtém piada da Official Joke API"""
    print(f"\n{CYAN}⏳ Buscando piada...{RESET}")
    dados = fazer_requisicao(JOKE_APIS["official_joke_api"]["url"])
    if dados:
        return parse_official_joke_api(dados)
    return None


def obter_piada_jokeapi() -> Optional[str]:
    """Obtém piada da JokeAPI"""
    print(f"\n{CYAN}⏳ Buscando piada...{RESET}")
    dados = fazer_requisicao(JOKE_APIS["jokeapi"]["url"])
    if dados:
        return parse_jokeapi(dados)
    return None


def obter_fato_aleatorio() -> Optional[str]:
    """Obtém fato aleatório da Useless Facts API"""
    print(f"\n{CYAN}⏳ Buscando fato aleatório...{RESET}")
    dados = fazer_requisicao(JOKE_APIS["uselessfacts"]["url"])
    if dados:
        return parse_useless_facts(dados)
    return None


# ==============================================================================
# --- PIADAS OFFLINE (FALLBACK) ---
# ==============================================================================

PIADAS_OFFLINE = [
    {
        "setup": "Por que o livro de matemática se suicidou?",
        "punchline": "Porque tinha muitos problemas!"
    },
    {
        "setup": "O que um Python disse pro Java?",
        "punchline": "Vem cá que eu te importo! 🐍"
    },
    {
        "setup": "Como é que o Batman vai ao banheiro?",
        "punchline": "Bat-homem!"
    },
    {
        "setup": "Qual é o cúmulo da falta de jeito?",
        "punchline": "Amarrar os sapatos e cair da escada!"
    },
    {
        "setup": "O que é um crocodilo usando roupas?",
        "punchline": "Um crocodilo usando roupas!"
    },
    {
        "setup": "Por que a galinha atravessou a rua?",
        "punchline": "Para chegar do outro lado! 🐔"
    },
    {
        "setup": "Qual é o melhor xingamento de um programador?",
        "punchline": "Seu código não compila!"
    },
    {
        "setup": "O que é preto, branco e vermelho?",
        "punchline": "Um panda envergonhado!"
    },
    {
        "setup": "Como se chama um urso sem dentes?",
        "punchline": "Bala mastigada!"
    },
    {
        "setup": "Qual é a piada favorita do Python?",
        "punchline": "print('Olá Mundo!')"
    }
]


def obter_piada_offline() -> str:
    """Retorna uma piada aleatória do banco local"""
    import random
    piada = random.choice(PIADAS_OFFLINE)
    return f"{piada['setup']}\n\n{AMARELO}→ {piada['punchline']}{RESET}"


# ==============================================================================
# --- INTERFACE PRINCIPAL ---
# ==============================================================================


def exibir_menu():
    """Exibe o menu principal do gerador de piadas"""
    limpar_tela()
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(f"{ROXO}{BOLD}      🎭 JOKE GENERATOR - Sistema de Piadas       {RESET}")
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(f"\n{BRANCO}Escolha uma forma de obter piadas:{RESET}\n")
    print(f"{VERDE}1.  😂 Piada Aleatória (Official Joke API){RESET}")
    print(f"{AMARELO}2.  🤣 Piada com Punch (JokeAPI){RESET}")
    print(f"{CYAN}3.  📚 Fato Aleatório (Useless Facts){RESET}")
    print(f"{VERDE}4.  🎲 Piada Aleatória (Seleção Automática){RESET}")
    print(f"{ROXO}5.  💾 Piada Offline (Banco Local){RESET}")
    print(f"{AMARELO}6.  📊 Ver Histórico de Piadas{RESET}")
    print(f"{CYAN}7.  💬 Modo Contínuo (Piadas Infinitas){RESET}")
    print(f"{CYAN}{BOLD}===================================================={RESET}")
    print(f"{VERMELHO}{BOLD}8.  🚪 Voltar ao Menu do LOTOMAX{RESET}")
    print(f"{CYAN}{BOLD}===================================================={RESET}")


def modo_continuo():
    """Modo contínuo de piadas - gera piadas infinitamente"""
    print(f"\n{CYAN}{BOLD}===== MODO CONTÍNUO DE PIADAS ====={RESET}")
    print(f"{AMARELO}Digite 'SAIR' para voltar ao menu\n{RESET}")

    contador = 0
    historico = []

    while True:
        contador += 1
        print(f"\n{CYAN}--- Piada #{contador} ---{RESET}")

        # Alterna entre as 3 APIs
        apis = ["oficial", "jokeapi", "fatos"]
        api_escolhida = apis[(contador - 1) % 3]

        piada = None
        if api_escolhida == "oficial":
            piada = obter_piada_oficial()
        elif api_escolhida == "jokeapi":
            piada = obter_piada_jokeapi()
        elif api_escolhida == "fatos":
            piada = obter_fato_aleatorio()

        if piada:
            print(f"\n{VERDE}{piada}{RESET}")
            historico.append(piada)
        else:
            print(f"{AMARELO}Usando piada offline...{RESET}")
            piada = obter_piada_offline()
            print(f"\n{VERDE}{piada}{RESET}")
            historico.append(piada)

        resposta = input(
            f"\n{BOLD}Pressione ENTER para próxima piada ou 'SAIR' para menu: {RESET}"
        ).strip().upper()

        if resposta == "SAIR":
            print(
                f"\n{VERDE}✅ Você viu {contador} piadas nesta sessão!{RESET}"
            )
            break

        time.sleep(1)


def exibir_historico(historico: List[str]):
    """Exibe o histórico de piadas da sessão"""
    if not historico:
        print(f"\n{AMARELO}⚠️ Nenhuma piada no histórico ainda.{RESET}")
        return

    print(f"\n{CYAN}{BOLD}===== HISTÓRICO DE PIADAS ({len(historico)}) ====={RESET}")
    for idx, piada in enumerate(historico, 1):
        print(f"\n{ROXO}[Piada #{idx}]:{RESET}")
        print(f"{piada}")
        print(f"{CYAN}{'-' * 50}{RESET}")


def main():
    """Função principal - Loop do gerador de piadas"""
    historico = []

    while True:
        exibir_menu()
        opcao = input(f"\n{BOLD}Escolha uma opção (1-8): {RESET}").strip()

        if opcao == "1":
            piada = obter_piada_oficial()
            if piada:
                print(f"\n{VERDE}{BOLD}😂 PIADA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)
            else:
                print(f"{AMARELO}Usando piada offline como fallback...{RESET}")
                piada = obter_piada_offline()
                print(f"\n{VERDE}{BOLD}😂 PIADA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)

        elif opcao == "2":
            piada = obter_piada_jokeapi()
            if piada:
                print(f"\n{VERDE}{BOLD}🤣 PIADA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)
            else:
                print(f"{AMARELO}Usando piada offline como fallback...{RESET}")
                piada = obter_piada_offline()
                print(f"\n{VERDE}{BOLD}🤣 PIADA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)

        elif opcao == "3":
            fato = obter_fato_aleatorio()
            if fato:
                print(f"\n{VERDE}{BOLD}📚 FATO ALEATÓRIO:{RESET}")
                print(f"\n{BRANCO}{fato}{RESET}")
                historico.append(fato)
            else:
                print(f"{VERMELHO}❌ Erro ao obter fato. Tente novamente.{RESET}")

        elif opcao == "4":
            import random
            apis_disponiveis = [
                ("Official Joke API", obter_piada_oficial),
                ("JokeAPI", obter_piada_jokeapi),
                ("Useless Facts", obter_fato_aleatorio)
            ]
            nome_api, funcao_api = random.choice(apis_disponiveis)
            print(f"\n{AMARELO}Usando: {nome_api}{RESET}")

            piada = funcao_api()
            if piada:
                print(f"\n{VERDE}{BOLD}🎲 PIADA ALEATÓRIA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)
            else:
                print(f"{AMARELO}Usando piada offline como fallback...{RESET}")
                piada = obter_piada_offline()
                print(f"\n{VERDE}{BOLD}🎲 PIADA ALEATÓRIA:{RESET}")
                print(f"\n{BRANCO}{piada}{RESET}")
                historico.append(piada)

        elif opcao == "5":
            piada = obter_piada_offline()
            print(f"\n{VERDE}{BOLD}💾 PIADA DO BANCO LOCAL:{RESET}")
            print(f"\n{BRANCO}{piada}{RESET}")
            historico.append(piada)

        elif opcao == "6":
            exibir_historico(historico)
            input(f"\n{AMARELO}Pressione ENTER para voltar ao menu...{RESET}")

        elif opcao == "7":
            modo_continuo()

        elif opcao == "8":
            print(f"\n{VERDE}✅ Voltando ao LOTOMAX AI...{RESET}")
            break

        else:
            print(f"\n{VERMELHO}❌ Opção inválida!{RESET}")
            time.sleep(1)

        input(f"\n{AMARELO}Pressione ENTER para voltar ao menu...{RESET}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{VERMELHO}⚠️ Programa interrompido pelo usuário.{RESET}")
        sys.exit(0)
