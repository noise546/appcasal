// Debug das categorias para a página de jogo
function inicializarDebugCategorias(categorias, nome1, nome2) {
    console.log('=== DEBUG CATEGORIAS ===');
    
    // Definir categorias selecionadas para esta sessão
    categoriasSelecionadas = categorias;
    
    console.log('Categorias do servidor:', categorias);
    console.log('Categorias após atribuição:', categoriasSelecionadas);
    console.log('Tipo das categorias:', typeof categoriasSelecionadas);
    console.log('É array?', Array.isArray(categoriasSelecionadas));
    console.log('Comprimento:', categoriasSelecionadas ? categoriasSelecionadas.length : 'undefined');
    
    // Definir nomes dos jogadores
    window.nome1 = nome1;
    window.nome2 = nome2;
    console.log('Jogadores definidos:', nome1, nome2);
    console.log('Jogadores no window:', window.nome1, window.nome2);
    
    // Verificar se as categorias foram carregadas corretamente
    if (!categoriasSelecionadas || categoriasSelecionadas.length === 0) {
        console.error('❌ ERRO: Nenhuma categoria encontrada!');
        console.error('Categorias é null/undefined?', categoriasSelecionadas === null || categoriasSelecionadas === undefined);
        console.error('Categorias é array vazio?', Array.isArray(categoriasSelecionadas) && categoriasSelecionadas.length === 0);
    } else {
        console.log('✅ Categorias carregadas com sucesso:', categoriasSelecionadas);
        console.log('✅ Número de categorias:', categoriasSelecionadas.length);
    }
    
    console.log('=== FIM DEBUG CATEGORIAS ===');
}
