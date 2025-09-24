# 💕 Jogo de Casais - Aplicativo Web Sensual

Um aplicativo web interativo e lúdico desenvolvido para casais adultos, oferecendo uma experiência personalizada com desafios sensuais e jogos íntimos.

## 🎯 Características Principais

- **Interface moderna e sensual** com design responsivo
- **Sistema de categorias** personalizáveis (Leve, Preliminares, Oral, Anal, Extremo)
- **Sorteio dinâmico** de desafios baseado nas categorias selecionadas
- **Banco de dados SQLite** para armazenar desafios e sessões
- **Sistema de personalização** para adicionar novos desafios
- **Navegação intuitiva** entre diferentes telas

## 🛠️ Tecnologias Utilizadas

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python com Flask
- **Banco de Dados**: SQLite
- **Estilização**: CSS Gradients e Animações

## 📋 Funcionalidades

### 1. Tela de Início
- Formulário para inserir nomes dos participantes
- Seleção do tipo de casal (Hetero, Gay, Lésbica)
- Validação de dados obrigatórios

### 2. Seleção de Categorias
- Cards interativos para cada categoria
- Seleção múltipla de categorias
- Validação de pelo menos uma categoria selecionada

### 3. Tela de Jogo
- Interface com círculos representando os jogadores
- Botão "GO" central para sortear desafios
- Exibição animada dos desafios sorteados
- Botão para próximo desafio

### 4. Sistema de Configurações
- Adicionar novos desafios personalizados
- Visualizar lista de desafios existentes
- Configurações gerais do aplicativo

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. **Clone ou baixe o projeto**
```bash
git clone <url-do-repositorio>
cd app_casal
```

2. **Instale as dependências**
```bash
pip install -r requirements.txt
```

3. **Execute o aplicativo**
```bash
python app.py
```

4. **Acesse no navegador**
```
http://localhost:5000
```

## 📁 Estrutura do Projeto

```
app_casal/
│
├── app.py                         # Aplicação Flask principal
├── requirements.txt              # Dependências Python
├── README.md                     # Documentação
│
├── /static/                      # Arquivos estáticos
│   ├── /css/
│   │   └── style.css             # Estilos CSS
│   ├── /js/
│   │   └── script.js             # JavaScript interativo
│   └── /images/                  # Imagens e ícones
│
├── /templates/                   # Templates HTML
│   ├── base.html                 # Template base
│   ├── home.html                 # Página inicial
│   ├── categorias.html           # Seleção de categorias
│   ├── jogo.html                 # Tela principal do jogo
│   └── config.html               # Configurações
│
├── /database/                    # Banco de dados
│   └── couple_game.db           # Arquivo SQLite
│
└── /utils/                       # Utilitários (opcional)
    └── helpers.py               # Funções auxiliares
```

## 🎨 Design e UX

### Paleta de Cores
- **Rosa/Roxo**: `#ff6b9d` → `#c44569` (gradiente principal)
- **Verde**: `#00b894` → `#00cec9` (botão GO)
- **Roxo**: `#6c5ce7` → `#a29bfe` (botões secundários)
- **Vermelho**: `#e17055` → `#d63031` (botões de perigo)

### Características Visuais
- Gradientes suaves e modernos
- Animações CSS fluidas
- Design responsivo para mobile
- Efeitos hover interativos
- Cards com backdrop-filter

## 🔧 Funcionalidades Técnicas

### Banco de Dados
- **Tabela Jogador**: Armazena informações dos participantes
- **Tabela Desafio**: Contém todos os desafios disponíveis
- **Tabela Sessao**: Registra histórico de partidas

### API Endpoints
- `GET /`: Página inicial
- `POST /categorias`: Processa dados dos jogadores
- `GET /jogo`: Tela principal do jogo
- `POST /sortear_desafio`: Sorteia desafio aleatório
- `POST /salvar_categorias`: Salva categorias selecionadas
- `GET /config`: Página de configurações
- `POST /adicionar_desafio`: Adiciona novo desafio

### JavaScript Features
- Gerenciamento de estado das categorias
- Validação de formulários
- Animações e transições
- Comunicação AJAX com o backend
- Sistema de alertas

## ⚠️ Avisos Importantes

### Conteúdo Adulto
- Este aplicativo é destinado **APENAS** para adultos (+18)
- Contém conteúdo sensual e íntimo
- Respeite sempre os limites do seu parceiro

### Segurança
- Use proteção quando necessário
- Comunicação é fundamental
- Pare imediatamente se algo não estiver confortável
- Todos os desafios são revisados para segurança

## 🎮 Como Jogar

1. **Início**: Preencha os nomes e tipo de casal
2. **Categorias**: Selecione as categorias desejadas
3. **Jogo**: Clique em "GO" para sortear desafios
4. **Execução**: Leia e execute o desafio com seu parceiro
5. **Continuar**: Clique em "Próximo Desafio" para continuar

## 🔄 Personalização

### Adicionar Novos Desafios
1. Acesse a página de Configurações
2. Preencha categoria, descrição e nível
3. Clique em "Salvar Desafio"
4. O novo desafio estará disponível no jogo

### Categorias Disponíveis
- **Leve**: Carinhos e massagens suaves
- **Preliminares**: Beijos e carinhos sensuais
- **Oral**: Sexo oral e técnicas avançadas
- **Anal**: Exploração anal com cuidado
- **Extremo**: BDSM e práticas avançadas

## 🐛 Solução de Problemas

### Erro de Dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Erro de Banco de Dados
- Delete o arquivo `database/couple_game.db`
- Reinicie o aplicativo (será recriado automaticamente)

### Problemas de Porta
- Altere a porta no arquivo `app.py` linha 150
- Verifique se a porta 5000 não está em uso

## 📝 Licença

Este projeto é desenvolvido para fins educacionais e de entretenimento. Use com responsabilidade e respeito.

## 🤝 Contribuições

Contribuições são bem-vindas! Por favor:
- Mantenha o código limpo e documentado
- Teste suas alterações
- Respeite as diretrizes de segurança
- Siga o padrão de design existente

---

**Divirta-se com responsabilidade! 💕** 