// Variáveis globais
let categoriasSelecionadas = [];
let desafioAtual = null;
let nome1 = '';
let nome2 = '';

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    inicializarApp();
});

function inicializarApp() {
    // Adicionar event listeners para categorias
    const categoriaCards = document.querySelectorAll('.categoria-card');
    categoriaCards.forEach(card => {
        card.addEventListener('click', toggleCategoria);
    });

    // Adicionar event listener para o botão GO
    const btnGo = document.querySelector('.btn-go');
    console.log('Botão GO encontrado:', btnGo);
    if (btnGo) {
        btnGo.addEventListener('click', sortearDesafio);
        console.log('Event listener adicionado ao botão GO');
    } else {
        console.error('Botão GO não encontrado!');
    }

    // Adicionar event listeners para formulários
    const formInicio = document.getElementById('form-inicio');
    if (formInicio) {
        formInicio.addEventListener('submit', handleFormInicio);
    }

    const formCategorias = document.getElementById('form-categorias');
    if (formCategorias) {
        formCategorias.addEventListener('submit', handleFormCategorias);
    }

    // Adicionar event listeners para configurações
    const formNovoDesafio = document.getElementById('form-novo-desafio');
    if (formNovoDesafio) {
        formNovoDesafio.addEventListener('submit', handleNovoDesafio);
    }
    
    // Inicializar estado das categorias se estivermos na página de categorias
    if (document.querySelector('.categorias-grid')) {
        inicializarCategorias();
    }
}

// Inicializar estado das categorias
function inicializarCategorias() {
    console.log('Inicializando categorias...');
    console.log('Categorias selecionadas:', categoriasSelecionadas);
    
    // Verificar se há categorias já selecionadas na sessão
    if (categoriasSelecionadas && categoriasSelecionadas.length > 0) {
        console.log('Aplicando categorias selecionadas aos cards...');
        categoriasSelecionadas.forEach(categoria => {
            const card = document.querySelector(`[data-categoria="${categoria}"]`);
            if (card) {
                card.classList.add('selecionada');
                console.log(`Categoria ${categoria} aplicada ao card`);
            } else {
                console.warn(`Card não encontrado para categoria: ${categoria}`);
            }
        });
    } else {
        console.log('Nenhuma categoria pré-selecionada encontrada');
    }
    
    // Atualizar contador e tags
    atualizarContadorCategorias();
    atualizarTagsCategorias();
    atualizarBotaoContinuar();
}

// Toggle de categorias
function toggleCategoria(event) {
    const card = event.currentTarget;
    const categoria = card.dataset.categoria;
    
    console.log(`Toggle categoria: ${categoria}`);
    console.log(`Card tem classe selecionada?`, card.classList.contains('selecionada'));
    console.log(`Categorias antes:`, categoriasSelecionadas);
    
    if (card.classList.contains('selecionada')) {
        card.classList.remove('selecionada');
        categoriasSelecionadas = categoriasSelecionadas.filter(cat => cat !== categoria);
        console.log(`Categoria ${categoria} removida`);
    } else {
        card.classList.add('selecionada');
        categoriasSelecionadas.push(categoria);
        console.log(`Categoria ${categoria} adicionada`);
    }
    
    console.log(`Categorias depois:`, categoriasSelecionadas);
    
    // Atualizar contador e tags
    atualizarContadorCategorias();
    atualizarTagsCategorias();
    atualizarBotaoContinuar();
}

// Atualizar contador de categorias
function atualizarContadorCategorias() {
    const contador = document.getElementById('contador-categorias');
    if (contador) {
        contador.textContent = categoriasSelecionadas.length;
    }
}

// Atualizar tags das categorias selecionadas
function atualizarTagsCategorias() {
    const container = document.getElementById('categorias-selecionadas');
    if (!container) return;
    
    container.innerHTML = '';
    
    categoriasSelecionadas.forEach(categoria => {
        const tag = document.createElement('div');
        tag.className = 'categoria-tag';
        tag.innerHTML = `
            <span>${categoria}</span>
            <button class="remove-tag" onclick="removerCategoria('${categoria}')">×</button>
        `;
        container.appendChild(tag);
    });
}

// Remover categoria específica
function removerCategoria(categoria) {
    categoriasSelecionadas = categoriasSelecionadas.filter(cat => cat !== categoria);
    
    // Remover classe selecionada do card
    const card = document.querySelector(`[data-categoria="${categoria}"]`);
    if (card) {
        card.classList.remove('selecionada');
    }
    
    atualizarContadorCategorias();
    atualizarTagsCategorias();
    atualizarBotaoContinuar();
}

// Atualizar botão de continuar baseado nas categorias selecionadas
function atualizarBotaoContinuar() {
    const btnContinuar = document.querySelector('.btn-continuar');
    if (btnContinuar) {
        if (categoriasSelecionadas.length > 0) {
            btnContinuar.disabled = false;
            btnContinuar.classList.remove('btn-disabled');
            btnContinuar.textContent = `🎮 Começar Jogo (${categoriasSelecionadas.length})`;
        } else {
            btnContinuar.disabled = true;
            btnContinuar.classList.add('btn-disabled');
            btnContinuar.textContent = '🎮 Começar Jogo';
        }
    }
}

// Handle do formulário de início
function handleFormInicio(event) {
    const nome1 = document.getElementById('nome1').value.trim();
    const nome2 = document.getElementById('nome2').value.trim();
    const tipoCasal = document.getElementById('tipo_casal').value;
    
    if (!nome1 || !nome2) {
        event.preventDefault();
        mostrarAlerta('Por favor, preencha os nomes dos participantes.');
        return;
    }
    
    // Deixar o formulário ser enviado normalmente para seguir o redirect do servidor
}

// Handle do formulário de categorias
function handleFormCategorias(event) {
    event.preventDefault();
    
    console.log('Categorias selecionadas antes de enviar:', categoriasSelecionadas);
    
    if (categoriasSelecionadas.length === 0) {
        mostrarAlerta('Por favor, selecione pelo menos uma categoria.');
        return;
    }
    
    // Salvar categorias selecionadas
    fetch('/salvar_categorias', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            categorias: categoriasSelecionadas
        })
    })
    .then(response => {
        console.log('Resposta do servidor:', response);
        return response.json();
    })
    .then(data => {
        console.log('Dados recebidos:', data);
        if (data.sucesso) {
            console.log('Categorias salvas com sucesso, redirecionando...');
            window.location.href = '/jogo';
        } else {
            mostrarAlerta('Erro ao salvar categorias.');
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        mostrarAlerta('Erro ao salvar categorias.');
    });
}

// Sortear desafio
async function sortearDesafio() {
    console.log('=== INÍCIO DA FUNÇÃO SORTEAR DESAFIO ===');
    console.log('Função sortearDesafio chamada!');
    console.log('Categorias selecionadas globais:', categoriasSelecionadas);
    console.log('Tipo das categorias:', typeof categoriasSelecionadas);
    console.log('É array?', Array.isArray(categoriasSelecionadas));
    
    const btnGo = document.querySelector('.btn-go');
    const desafioContainer = document.querySelector('.desafio-container');
    
    if (!btnGo) {
        console.error('Botão GO não encontrado na função sortearDesafio');
        return;
    }
    
    // Verificar se há categorias selecionadas
    if (!categoriasSelecionadas || categoriasSelecionadas.length === 0) {
        console.error('❌ Nenhuma categoria selecionada!');
        console.error('Categorias:', categoriasSelecionadas);
        mostrarAlerta('Nenhuma categoria selecionada. Volte e selecione pelo menos uma categoria.');
        return;
    }
    
    console.log('✅ Categorias válidas encontradas:', categoriasSelecionadas);
    
    // Adicionar efeito de loading
    btnGo.innerHTML = '<div class="loading"></div>';
    btnGo.disabled = true;
    
    try {
        console.log('Enviando categorias para o servidor:', categoriasSelecionadas);
        const response = await fetch('/sortear_desafio', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                categorias: categoriasSelecionadas
            })
        });
        
        console.log('Resposta do servidor:', response);
        const data = await response.json();
        console.log('Dados recebidos do servidor:', data);
        
        if (data.erro) {
            console.error('Erro do servidor:', data.erro);
            mostrarAlerta(data.erro);
            return;
        }
        
        // Sortear qual jogador deve executar o desafio
        const jogadores = [window.nome1, window.nome2];
        console.log('Jogadores disponíveis:', jogadores);
        const jogadorSorteado = jogadores[Math.floor(Math.random() * jogadores.length)];
        console.log('Jogador sorteado:', jogadorSorteado);
        
        // Adicionar o jogador sorteado aos dados
        data.jogador = jogadorSorteado;
        
        console.log('✅ Desafio sorteado com sucesso:', data);
        
        // Mostrar desafio sorteado
        mostrarDesafio(data);
        
    } catch (error) {
        console.error('Erro:', error);
        mostrarAlerta('Erro ao sortear desafio.');
    } finally {
        // Restaurar botão
        btnGo.innerHTML = 'GO';
        btnGo.disabled = false;
    }
    
    console.log('=== FIM DA FUNÇÃO SORTEAR DESAFIO ===');
}

// Mostrar desafio sorteado
function mostrarDesafio(desafio) {
    console.log('=== MOSTRAR DESAFIO ===');
    console.log('Dados do desafio recebidos:', desafio);
    console.log('Jogador no desafio:', desafio.jogador);
    console.log('Tipo do jogador:', typeof desafio.jogador);
    
    const desafioContainer = document.querySelector('.desafio-container');
    
    if (!desafioContainer) {
        console.error('Container de desafio não encontrado!');
        return;
    }
    
    // Verificar se o jogador está definido
    if (!desafio.jogador || desafio.jogador === 'undefined' || desafio.jogador === 'null') {
        console.error('❌ Jogador não definido no desafio!');
        desafio.jogador = 'Jogador não definido';
    }
    
    const html = `
        <div class="jogador-sorteado">
            <span class="jogador-label">🎯 Quem executa:</span>
            <span class="jogador-nome">${desafio.jogador}</span>
        </div>
        <div class="desafio-categoria">${desafio.categoria}</div>
        <div class="desafio-texto">${desafio.descricao}</div>
        <div class="desafio-nivel">Nível: ${desafio.nivel}</div>
        <button class="btn btn-secondary mt-20" onclick="sortearDesafio()">Próximo Desafio</button>
    `;
    
    console.log('HTML gerado:', html);
    
    desafioContainer.innerHTML = html;
    desafioContainer.style.display = 'block';
    
    // Adicionar animação
    desafioContainer.classList.add('pulse');
    setTimeout(() => {
        desafioContainer.classList.remove('pulse');
    }, 2000);
    
    console.log('=== FIM MOSTRAR DESAFIO ===');
}

// Handle do formulário de novo desafio
function handleNovoDesafio(event) {
    event.preventDefault();
    
    const categoria = document.getElementById('nova-categoria').value.trim();
    const descricao = document.getElementById('nova-descricao').value.trim();
    const nivel = document.getElementById('novo-nivel').value;
    
    if (!categoria || !descricao) {
        mostrarAlerta('Por favor, preencha todos os campos.');
        return;
    }
    
    fetch('/adicionar_desafio', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            categoria: categoria,
            descricao: descricao,
            nivel: nivel
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.sucesso) {
            mostrarAlerta('Desafio adicionado com sucesso!', 'success');
            event.target.reset();
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        mostrarAlerta('Erro ao adicionar desafio.');
    });
}

// Carregar desafios existentes
function carregarDesafios() {
    fetch('/obter_desafios')
    .then(response => response.json())
    .then(desafios => {
        const container = document.querySelector('.desafios-lista');
        if (!container) return;
        
        const html = desafios.map(desafio => `
            <div class="desafio-item">
                <div class="desafio-categoria">${desafio.categoria}</div>
                <div class="desafio-texto">${desafio.descricao}</div>
                <div class="desafio-nivel">${desafio.nivel}</div>
            </div>
        `).join('');
        
        container.innerHTML = html;
    })
    .catch(error => {
        console.error('Erro:', error);
    });
}

// Mostrar alerta
function mostrarAlerta(mensagem, tipo = 'error') {
    // Criar elemento de alerta
    const alerta = document.createElement('div');
    alerta.className = `alerta alerta-${tipo}`;
    alerta.textContent = mensagem;
    
    // Estilos do alerta
    alerta.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        border-radius: 10px;
        color: white;
        font-weight: 600;
        z-index: 1000;
        animation: slideInRight 0.3s ease;
        max-width: 300px;
    `;
    
    if (tipo === 'error') {
        alerta.style.background = 'linear-gradient(45deg, #e17055, #d63031)';
    } else {
        alerta.style.background = 'linear-gradient(45deg, #00b894, #00cec9)';
    }
    
    // Adicionar ao DOM
    document.body.appendChild(alerta);
    
    // Remover após 3 segundos
    setTimeout(() => {
        alerta.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(alerta);
        }, 300);
    }, 3000);
}

// Adicionar estilos de animação para alertas
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .btn-disabled {
        opacity: 0.5;
        cursor: not-allowed;
    }
    
    .desafio-item {
        background: rgba(255,255,255,0.9);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
`;
document.head.appendChild(style);

// Função para voltar à tela anterior
function voltar() {
    window.history.back();
}

// Função para ir para configurações
function irParaConfig() {
    window.location.href = '/config';
}

// Função para ir para home
function irParaHome() {
    window.location.href = '/';
}

// Função de teste para debug das categorias
function testarCategorias() {
    console.log('=== TESTE DE CATEGORIAS ===');
    console.log('Categorias selecionadas:', categoriasSelecionadas);
    console.log('Tipo:', typeof categoriasSelecionadas);
    console.log('É array?', Array.isArray(categoriasSelecionadas));
    console.log('Comprimento:', categoriasSelecionadas.length);
    
    // Testar seleção manual
    const cards = document.querySelectorAll('.categoria-card');
    console.log('Cards encontrados:', cards.length);
    
    cards.forEach((card, index) => {
        const categoria = card.dataset.categoria;
        const isSelected = card.classList.contains('selecionada');
        console.log(`Card ${index}: ${categoria} - Selecionado: ${isSelected}`);
    });
    
    // Testar se o botão está habilitado
    const btnContinuar = document.querySelector('.btn-continuar');
    console.log('Botão continuar habilitado:', !btnContinuar.disabled);
    
    console.log('=== FIM TESTE ===');
}

// Função para remover categoria "Extremo"
function removerCategoriaExtremo() {
    if (!confirm('⚠️ ATENÇÃO: Esta ação é irreversível!\n\nVocê tem certeza que deseja remover a categoria "Extremo" e todos os seus desafios?')) {
        return;
    }
    
    if (!confirm('🚨 CONFIRMAÇÃO FINAL:\n\nEsta ação irá:\n• Remover TODOS os desafios da categoria "Extremo"\n• Remover a opção "Extremo" da interface\n• Esta ação NÃO pode ser desfeita\n\nContinuar?')) {
        return;
    }
    
    console.log('Iniciando remoção da categoria "Extremo"...');
    
    fetch('/remover_categoria_extremo', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        console.log('Resposta do servidor:', data);
        if (data.sucesso) {
            mostrarAlerta(data.mensagem, 'success');
            // Recarregar a lista de desafios
            if (typeof carregarDesafios === 'function') {
                carregarDesafios();
            }
        } else {
            mostrarAlerta('Erro ao remover categoria: ' + data.erro);
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        mostrarAlerta('Erro ao remover categoria "Extremo".');
    });
} 