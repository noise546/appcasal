"""
Utilitários para o aplicativo Jogo de Casais
"""

import random
from datetime import datetime
from typing import List, Dict, Any

def gerar_id_unico() -> str:
    """Gera um ID único baseado em timestamp e número aleatório"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_num = random.randint(1000, 9999)
    return f"{timestamp}{random_num}"

def validar_nome(nome: str) -> bool:
    """Valida se o nome é válido"""
    if not nome or len(nome.strip()) < 2:
        return False
    return True

def validar_tipo_casal(tipo: str) -> bool:
    """Valida se o tipo de casal é válido"""
    tipos_validos = ['hetero', 'gay', 'lesbica']
    return tipo.lower() in tipos_validos

def validar_categoria(categoria: str) -> bool:
    """Valida se a categoria é válida"""
    categorias_validas = ['Leve', 'Preliminares', 'Oral', 'Anal', 'Extremo']
    return categoria in categorias_validas

def validar_nivel(nivel: str) -> bool:
    """Valida se o nível é válido"""
    niveis_validos = ['Leve', 'Médio', 'Alto', 'Extremo']
    return nivel in niveis_validos

def sanitizar_texto(texto: str) -> str:
    """Remove caracteres especiais e sanitiza o texto"""
    import re
    # Remove caracteres especiais mas mantém acentos
    texto = re.sub(r'[<>"\']', '', texto)
    return texto.strip()

def formatar_data(data: datetime) -> str:
    """Formata data para exibição"""
    return data.strftime("%d/%m/%Y %H:%M")

def obter_cor_categoria(categoria: str) -> str:
    """Retorna a cor CSS para cada categoria"""
    cores = {
        'Leve': 'linear-gradient(45deg, #00b894, #00cec9)',
        'Preliminares': 'linear-gradient(45deg, #fdcb6e, #e17055)',
        'Oral': 'linear-gradient(45deg, #e84393, #fd79a8)',
        'Anal': 'linear-gradient(45deg, #6c5ce7, #a29bfe)',
        'Extremo': 'linear-gradient(45deg, #d63031, #e17055)'
    }
    return cores.get(categoria, 'linear-gradient(45deg, #ff6b9d, #c44569)')

def obter_icone_categoria(categoria: str) -> str:
    """Retorna o emoji/ícone para cada categoria"""
    icones = {
        'Leve': '😊',
        'Preliminares': '💋',
        'Oral': '👄',
        'Anal': '🍑',
        'Extremo': '🔥'
    }
    return icones.get(categoria, '🎯')

def calcular_idade_minima(tipo_casal: str) -> int:
    """Retorna a idade mínima recomendada baseada no tipo de casal"""
    # Por padrão, todos os tipos são +18
    return 18

def validar_desafio(desafio: Dict[str, Any]) -> bool:
    """Valida se um desafio é válido"""
    campos_obrigatorios = ['categoria', 'descricao', 'nivel']
    
    for campo in campos_obrigatorios:
        if campo not in desafio or not desafio[campo]:
            return False
    
    if not validar_categoria(desafio['categoria']):
        return False
    
    if not validar_nivel(desafio['nivel']):
        return False
    
    if len(desafio['descricao']) < 10:
        return False
    
    return True

def obter_desafios_por_nivel(nivel: str) -> List[Dict[str, Any]]:
    """Retorna desafios filtrados por nível"""
    from app import Desafio, db
    
    desafios = Desafio.query.filter_by(nivel=nivel).all()
    return [{
        'id': d.id,
        'categoria': d.categoria,
        'descricao': d.descricao,
        'nivel': d.nivel
    } for d in desafios]

def obter_estatisticas() -> Dict[str, Any]:
    """Retorna estatísticas do aplicativo"""
    from app import Jogador, Desafio, Sessao, db
    
    total_jogadores = Jogador.query.count()
    total_desafios = Desafio.query.count()
    total_sessoes = Sessao.query.count()
    
    # Contar desafios por categoria
    categorias = db.session.query(Desafio.categoria, db.func.count(Desafio.id)).group_by(Desafio.categoria).all()
    
    return {
        'total_jogadores': total_jogadores,
        'total_desafios': total_desafios,
        'total_sessoes': total_sessoes,
        'desafios_por_categoria': dict(categorias)
    }

def limpar_dados_sensiveis(texto: str) -> str:
    """Remove informações sensíveis do texto"""
    import re
    
    # Remove possíveis informações pessoais
    texto = re.sub(r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b', '[CPF]', texto)
    texto = re.sub(r'\b\d{11}\b', '[CPF]', texto)
    texto = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '[EMAIL]', texto)
    texto = re.sub(r'\b\d{2}\.\d{4,5}-\d{4}\b', '[TELEFONE]', texto)
    
    return texto

def gerar_relatorio_sessao(sessao_id: int) -> Dict[str, Any]:
    """Gera relatório de uma sessão específica"""
    from app import Sessao, db
    
    sessao = Sessao.query.get(sessao_id)
    if not sessao:
        return {}
    
    return {
        'id': sessao.id,
        'nome1': sessao.nome1,
        'nome2': sessao.nome2,
        'tipo_casal': sessao.tipo_casal,
        'categorias': sessao.categorias_selecionadas,
        'desafios': sessao.desafios_sorteados,
        'data': formatar_data(sessao.data_sessao)
    } 