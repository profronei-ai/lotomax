# 🎲 LOTOMAX AI v23.0

**Sistema Completo de Análise Preditiva e Garimpo de Elite para Lotofácil**

## 📋 Descrição

LOTOMAX AI é um sistema de inteligência artificial especializado em análise estatística, combinatória e preditiva para a Lotofácil da Caixa Econômica Federal.

### ✨ Funcionalidades Principais

- 🎲 **Geração de Jogos Aleatórios** com Auto-Garimpo para Cofre de Elite
- 📊 **Diagnóstico Completo** do Lote Guardado
- 🏆 **Cofre de Elite** para jogos com 13, 14 e 15 pontos
- 🔍 **Raio-X Estatístico** completo de jogos
- 🎯 **Score Preditivo** com análise de probabilidade
- 🧮 **Matriz Preditiva** com dezenas fixas e excluídas
- ⚡ **Gerador Quântico** com triângulos de adjacência
- 🔥 **Analisador de Dezenas Quentes/Frias** baseado em histórico
- 🛠️ **Otimizador Inteligente** para correção de jogos desalinhados
- 📐 **Análise Geométrica** (Moldura, Miolo, Linhas e Colunas)

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.8+
- Sem dependências externas (apenas libs padrão)

### Instalação

```bash
git clone https://github.com/profronei-ai/lotomax.git
cd lotomax
python main.py
```

## 📁 Estrutura do Projeto

```
lotomax/
├── main.py                 # 🎮 Ponto de entrada do sistema
├── src/
│   ├── __init__.py
│   ├── motor_estatistico.py    # ⚙️ Motor de cálculos estatísticos
│   ├── gerenciador_dados.py    # 💾 Persistência e carregamento
│   ├── validador.py            # ✅ Validações de jogos
│   └── cores.py                # 🎨 Definições de cores ANSI
├── opcoes/
│   ├── __init__.py
│   ├── opcoes_1_a_10.py        # Opções 1-10 do menu
│   ├── opcoes_11_a_17.py       # Opções 11-17 do menu
│   ├── opcao_18.py             # 🔥 Analisador de Quentes
│   └── opcao_19.py             # 📐 Gerador Quântico
├── dados_lotomax.json          # 📊 Arquivo de persistência
├── requirements.txt            # 📦 Dependências
├── .gitignore                  # 🚫 Arquivos ignorados
└── README.md                   # 📖 Este arquivo
```

## 🎮 Menu Principal

```
1.  🎲 Gerar Lote de Jogos Aleatórios (Com Auto-Garimpo ao Cofre)
2.  📊 DIAGNÓSTICO COMPLETO DO LOTE GUARDADO
3.  ⚙️ GERENCIAR/COLAR BANCO DE CONCURSOS
4.  🧪 CONFERIR JOGOS PREMIADOS
5.  📥 COLAR SEUS JOGOS PRÓPRIOS PARA O LOTE
6.  🔍 RAIO-X ESTATÍSTICO COMPLETO DE JOGOS
7.  🎯 SCORE PREDITIVO DO LOTE
8.  📝 DIGITAR JOGO APENAS PARA TESTAR
9.  ⚡ GERAR JOGOS COM BASE NOS 8 ÍMPARES MESTRES
10. 🧮 MATRIZ PREDITIVA COM DEZENAS FIXAS E EXCLUÍDAS
11. 📚 VER BANCO DOS CONCURSOS REGISTRADOS
12. 🚀 ELITE (EXTRAIR OS MELHORES JOGOS DO HISTÓRICO)
14. 🏆 COFRE DE JOGOS DE ELITE [13, 14 E 15pts]
15. 🔬 ANALISAR UM OU VÁRIOS JOGOS
17. 🛠️ OTIMIZADOR INTELIGENTE (ANALISA E CORRIGE JOGOS)
18. 🔥🧊 ANALISADOR DE DEZENAS QUENTES E PADRÕES
19. 📐🌡️ GERADOR QUÂNTICO (TRIÂNGULOS + FLUXO)
20. 🚪 SAIR DO SISTEMA
```

## 📊 Fundamentos Matemáticos

### Faixa Ideal de Soma
- **180 a 210**: Concentra ~71% de todos os sorteios oficiais
- Fora dessa faixa: Probabilidade residual < 1%

### Paridade (Ímpares/Pares)
- **Padrão Ideal**: 8 Ímpares / 7 Pares ou 7 Ímpares / 8 Pares
- **Padrão Aceitável**: 9 Ímpares / 6 Pares ou 6 Ímpares / 9 Pares
- Ocorrência: 82% dos concursos

### Dezenas Especiais
- **Primas**: 2, 3, 5, 7, 11, 13, 17, 19, 23 (média: 5-6 por jogo)
- **Fibonacci**: 1, 2, 3, 5, 8, 13, 21 (média: 3-5 por jogo)
- **Múltiplos de 3**: 3, 6, 9, 12, 15, 18, 21, 24 (média: 4-5 por jogo)

### Geometria do Volante
- **Moldura** (16 dezenas): 1,2,3,4,5,6,10,11,15,16,20,21,22,23,24,25
- **Miolo** (9 dezenas): 7,8,9,12,13,14,17,18,19
- Distribuição ideal: 9-10 na Moldura / 5-6 no Miolo

## 🔧 Configuração

O arquivo `dados_lotomax.json` é criado automaticamente e armazena:
- Banco de concursos históricos
- Cofre de Elite (jogos premiados)
- Últimas gerações de lotes

## 📈 Algoritmos Especiais

### Score Preditivo
Avalia a conformidade do jogo com padrões estatísticos gaussianos (0-100%).

### Otimizador Inteligente (Opção 17)
Corrige automaticamente jogos desalinhados através de:
- Algoritmo de troca iterativa
- Validação contra banco histórico
- Geração aleatória com restrições estatísticas

### Gerador Quântico (Opção 19)
Cria jogos baseados em:
- Classificação de dezenas (Estáveis, Bimodais, Frias)
- Triângulos de adjacência
- Fluxo matricial de energia

## 🤝 Contribuição

Este projeto é mantido por **profronei-ai**. Para sugestões ou melhorias:

1. Faça um Fork
2. Crie uma Branch (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m '✨ Descrição'`)
4. Push para a Branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📝 Licença

MIT License - Veja LICENSE para detalhes

## ⚠️ Aviso Legal

Este sistema é uma ferramenta de análise estatística e educacional. **Jogos de loteria são aleatoriedade pura**. Este software não garante ganhos ou prêmios. Use por sua conta e risco.

## 📞 Suporte

- 📧 Email: profronei-ai@github.com
- 💬 Issues: [GitHub Issues](https://github.com/profronei-ai/lotomax/issues)
- 🌐 Website: [profronei-ai.github.io](https://profronei-ai.github.io)

---

**Desenvolvido com ❤️ por profronei-ai**

*Última atualização: 2026-08-03*
