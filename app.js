// ============================================================================
// LOTOMAX AI v23.0 - JavaScript Application
// Sistema de Análise Preditiva para Lotofácil
// ============================================================================

// ============================================================================
// CONSTANTES E DADOS
// ============================================================================

const IMPARES_MESTRES = [1, 3, 5, 7, 9, 11, 13, 15];
const SET_PRIMOS = new Set([2, 3, 5, 7, 11, 13, 17, 19, 23]);
const SET_FIBONACCI = new Set([1, 2, 3, 5, 8, 13, 21]);
const SET_MOLDURA = new Set([1, 2, 3, 4, 5, 6, 10, 11, 15, 16, 20, 21, 22, 23, 24, 25]);
const SET_MIOLO = new Set([7, 8, 9, 12, 13, 14, 17, 18, 19]);

const PIADAS_OFFLINE = [
    { setup: "Por que o livro de matemática se suicidou?", punchline: "Porque tinha muitos problemas!" },
    { setup: "O que um Python disse pro Java?", punchline: "Vem cá que eu te importo! 🐍" },
    { setup: "Como é que o Batman vai ao banheiro?", punchline: "Bat-homem!" },
    { setup: "Qual é o cúmulo da falta de jeito?", punchline: "Amarrar os sapatos e cair da escada!" },
    { setup: "O que é um crocodilo usando roupas?", punchline: "Um crocodilo usando roupas!" },
    { setup: "Por que a galinha atravessou a rua?", punchline: "Para chegar do outro lado! 🐔" },
    { setup: "Qual é o melhor xingamento de um programador?", punchline: "Seu código não compila!" },
    { setup: "O que é preto, branco e vermelho?", punchline: "Um panda envergonhado!" },
    { setup: "Como se chama um urso sem dentes?", punchline: "Bala mastigada!" },
    { setup: "Qual é a piada favorita do Python?", punchline: "print('Olá Mundo!')" }
];

// ============================================================================
// VARIÁVEIS GLOBAIS
// ============================================================================

let lotosAtuais = [];
let cofreElite = [];
let historicoPiadas = [];

// ============================================================================
// FUNÇÕES DE MÓDULO
// ============================================================================

function mudarModulo(modulo) {
    // Esconder todos os módulos
    document.querySelectorAll('.module').forEach(m => m.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));

    // Mostrar módulo selecionado
    document.getElementById(modulo).classList.add('active');
    event.target.classList.add('active');
}

// ============================================================================
// FUNÇÕES DE CÁLCULO - MOTOR ESTATÍSTICO
// ============================================================================

function calcularSoma(jogo) {
    return jogo.reduce((a, b) => a + b, 0);
}

function contarImpares(jogo) {
    return jogo.filter(d => d % 2 !== 0).length;
}

function contarMoldura(jogo) {
    return jogo.filter(d => SET_MOLDURA.has(d)).length;
}

function contarPrimos(jogo) {
    return jogo.filter(d => SET_PRIMOS.has(d)).length;
}

function contarFibonacci(jogo) {
    return jogo.filter(d => SET_FIBONACCI.has(d)).length;
}

function gerarScorePreditivo(jogo) {
    let score = 100;
    const soma = calcularSoma(jogo);
    const imp = contarImpares(jogo);
    const moldura = contarMoldura(jogo);
    const primos = contarPrimos(jogo);

    if (soma < 170 || soma > 220) score -= 25;
    if (imp < 7 || imp > 9) score -= 20;
    if (moldura < 9 || moldura > 10) score -= 20;
    if (primos < 5 || primos > 7) score -= 15;

    return Math.max(0, score);
}

// ============================================================================
// FUNÇÕES LOTOMAX - GERAÇÃO DE JOGOS
// ============================================================================

function gerarJogo() {
    const jogo = [];
    const numeros = Array.from({ length: 25 }, (_, i) => i + 1);

    for (let i = 0; i < 15; i++) {
        const randomIndex = Math.floor(Math.random() * numeros.length);
        jogo.push(numeros[randomIndex]);
        numeros.splice(randomIndex, 1);
    }

    return jogo.sort((a, b) => a - b);
}

function gerarJogos() {
    const qtd = parseInt(document.getElementById('qtd-jogos').value) || 5;
    gerarJogosCustomizado();
}

function gerarJogosCustomizado() {
    const qtd = parseInt(document.getElementById('qtd-jogos').value) || 5;
    
    if (qtd < 1 || qtd > 100) {
        alert('Digite um número entre 1 e 100!');
        return;
    }

    lotosAtuais = [];
    for (let i = 0; i < qtd; i++) {
        lotosAtuais.push(gerarJogo());
    }

    exibirJogos();
    atualizarEstatisticas();
}

function exibirJogos() {
    const lista = document.getElementById('jogos-list');
    
    if (lotosAtuais.length === 0) {
        lista.innerHTML = '<p class="empty-state">Nenhum jogo gerado ainda.</p>';
        return;
    }

    lista.innerHTML = lotosAtuais.map((jogo, idx) => {
        const soma = calcularSoma(jogo);
        const impares = contarImpares(jogo);
        const score = gerarScorePreditivo(jogo);
        const moldura = contarMoldura(jogo);
        const primos = contarPrimos(jogo);

        return `
            <div class="jogo-card">
                <h4>Jogo #${idx + 1} | Score: ${score}%</h4>
                <div class="jogo-numbers">
                    ${jogo.map(n => `<span class="number-badge">${String(n).padStart(2, '0')}</span>`).join('')}
                </div>
                <div class="jogo-stats">
                    <div class="stat-item">
                        <span class="stat-label">Soma:</span>
                        <span>${soma}</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-label">Ímpares:</span>
                        <span>${impares}</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-label">Moldura:</span>
                        <span>${moldura}</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-label">Primos:</span>
                        <span>${primos}</span>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function analisarLote() {
    if (lotosAtuais.length === 0) {
        alert('Gere alguns jogos primeiro!');
        return;
    }

    const somas = lotosAtuais.map(calcularSoma);
    const mediaSoma = sumas.reduce((a, b) => a + b, 0) / somas.length;
    const impares = lotosAtuais.map(contarImpares);
    const mediaImpares = impares.reduce((a, b) => a + b, 0) / impares.length;
    const scores = lotosAtuais.map(gerarScorePreditivo);
    const mediaScore = scores.reduce((a, b) => a + b, 0) / scores.length;

    alert(`
📊 ANÁLISE DO LOTE
==================
Total de Jogos: ${lotosAtuais.length}
Média de Soma: ${mediaSoma.toFixed(2)}
Média de Ímpares: ${mediaImpares.toFixed(2)}
Score Médio: ${mediaScore.toFixed(1)}%

✅ Padrão ideal: Soma 180-210, Ímpares 7-9, Score 75%+
    `);
}

function mostrarOpcaoMatriz() {
    const fixas = prompt('Digite dezenas fixas (separadas por espaço) ou deixe em branco:');
    const excluidas = prompt('Digite dezenas excluídas (separadas por espaço) ou deixe em branco:');

    if (fixas === null || excluidas === null) return;

    const fixasArray = fixas ? fixas.split(' ').map(Number).filter(n => n >= 1 && n <= 25) : [];
    const excluidasArray = excluidas ? excluidas.split(' ').map(Number).filter(n => n >= 1 && n <= 25) : [];
    const disponiveis = Array.from({ length: 25 }, (_, i) => i + 1).filter(n => !fixasArray.includes(n) && !excluidasArray.includes(n));

    if (fixasArray.length + disponiveis.length < 15) {
        alert('Combinação impossível!');
        return;
    }

    lotosAtuais = [];
    for (let i = 0; i < 5; i++) {
        const combinacao = [];
        combinacao.push(...fixasArray);
        
        const faltantes = 15 - fixasArray.length;
        const indices = new Set();
        while (indices.size < faltantes) {
            indices.add(Math.floor(Math.random() * disponiveis.length));
        }
        
        indices.forEach(idx => combinacao.push(disponiveis[idx]));
        lotosAtuais.push(combinacao.sort((a, b) => a - b));
    }

    exibirJogos();
    atualizarEstatisticas();
}

function mostrarOpcaoImpares() {
    const pares = Array.from({ length: 25 }, (_, i) => i + 1).filter(n => n % 2 === 0);
    lotosAtuais = [];

    for (let i = 0; i < 5; i++) {
        const jogo = [...IMPARES_MESTRES];
        const paresEscolhidos = new Set();
        
        while (paresEscolhidos.size < 7) {
            paresEscolhidos.add(pares[Math.floor(Math.random() * pares.length)]);
        }
        
        jogo.push(...paresEscolhidos);
        lotosAtuais.push(jogo.sort((a, b) => a - b));
    }

    exibirJogos();
    atualizarEstatisticas();
}

function limparLote() {
    if (confirm('Deseja realmente limpar o lote?')) {
        lotosAtuais = [];
        exibirJogos();
        atualizarEstatisticas();
    }
}

function exportarJSON() {
    const dados = {
        lote: lotosAtuais,
        cofre: cofreElite,
        data: new Date().toLocaleString('pt-BR')
    };

    const json = JSON.stringify(dados, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `lotomax_${Date.now()}.json`;
    a.click();
    URL.revokeObjectURL(url);
}

// ============================================================================
// FUNÇÕES JOKE GENERATOR
// ============================================================================

async function obterPiada(tipo) {
    const container = document.getElementById('joke-container');
    container.innerHTML = '<div class="loading"></div> Buscando piada...';

    let piada = null;

    try {
        if (tipo === 'oficial') {
            const res = await fetch('https://official-joke-api.appspot.com/random_joke');
            const data = await res.json();
            piada = `${data.setup}<br><br><strong style="color: #dc2626;">→ ${data.punchline}</strong>`;
        } else if (tipo === 'jokeapi') {
            const res = await fetch('https://v2.jokeapi.dev/joke/Any?type=single');
            const data = await res.json();
            piada = data.joke || `${data.setup}<br><br><strong style="color: #dc2626;">→ ${data.delivery}</strong>`;
        } else if (tipo === 'facts') {
            const res = await fetch('https://uselessfacts.jsexample.com/random.json');
            const data = await res.json();
            piada = `📚 <strong>Fato Aleatório:</strong><br>${data.text}`;
        } else if (tipo === 'aleatorio') {
            const tipos = ['oficial', 'jokeapi', 'facts'];
            return obterPiada(tipos[Math.floor(Math.random() * tipos.length)]);
        }
    } catch (error) {
        console.log('Erro ao buscar piada, usando offline...');
        return obterPiadaOffline();
    }

    if (piada) {
        container.innerHTML = piada;
        historicoPiadas.unshift(piada);
        if (historicoPiadas.length > 20) historicoPiadas.pop();
        exibirHistoricoPiadas();
        atualizarEstatisticas();
    }
}

function obterPiadaOffline() {
    const piada = PIADAS_OFFLINE[Math.floor(Math.random() * PIADAS_OFFLINE.length)];
    const html = `${piada.setup}<br><br><strong style="color: #dc2626;">→ ${piada.punchline}</strong>`;
    document.getElementById('joke-container').innerHTML = html;
    historicoPiadas.unshift(html);
    if (historicoPiadas.length > 20) historicoPiadas.pop();
    exibirHistoricoPiadas();
    atualizarEstatisticas();
}

function exibirHistoricoPiadas() {
    const lista = document.getElementById('jokes-list');
    
    if (historicoPiadas.length === 0) {
        lista.innerHTML = '<p class="empty-state">Nenhuma piada vista ainda.</p>';
        return;
    }

    lista.innerHTML = historicoPiadas.map((piada, idx) => `
        <div class="joke-card">
            <h4>Piada #${idx + 1}</h4>
            <p>${piada}</p>
        </div>
    `).join('');
}

// ============================================================================
// FUNÇÕES DE ATUALIZAÇÃO
// ============================================================================

function atualizarEstatisticas() {
    document.getElementById('jogos-count').textContent = lotosAtuais.length;
    document.getElementById('cofre-count').textContent = cofreElite.length;
    document.getElementById('piadas-count').textContent = historicoPiadas.length;

    if (lotosAtuais.length > 0) {
        const scores = lotosAtuais.map(gerarScorePreditivo);
        const media = (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1);
        document.getElementById('score-avg').textContent = media + '%';
    }
}

// ============================================================================
// INICIALIZAÇÃO
// ============================================================================

document.addEventListener('DOMContentLoaded', () => {
    // Configurar event listeners de navegação
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.module').forEach(m => m.classList.remove('active'));
            
            e.target.classList.add('active');
            document.getElementById(e.target.dataset.module).classList.add('active');
        });
    });

    // Inicializar
    atualizarEstatisticas();
    exibirJogos();
    exibirHistoricoPiadas();
});
