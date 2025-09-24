from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import random
import os
from datetime import datetime
from config import config
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

app = Flask(__name__)

# Configuração baseada no ambiente
config_name = os.environ.get('FLASK_ENV', 'default')
app.config.from_object(config[config_name])

db = SQLAlchemy(app)

# Modelos do banco de dados
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    ultimo_login = db.Column(db.DateTime)
    total_jogos = db.Column(db.Integer, default=0)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Jogador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    tipo_casal = db.Column(db.String(20), nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)

class Desafio(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    categoria = db.Column(db.String(50), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    nivel = db.Column(db.String(20), nullable=False)

class Sessao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=True)
    nome1 = db.Column(db.String(100), nullable=False)
    nome2 = db.Column(db.String(100), nullable=False)
    tipo_casal = db.Column(db.String(20), nullable=False)
    categorias_selecionadas = db.Column(db.Text, nullable=False)
    desafios_sorteados = db.Column(db.Text, nullable=False)
    data_sessao = db.Column(db.DateTime, default=datetime.utcnow)
    ip_address = db.Column(db.String(45), nullable=True)  # Para rastrear usuários não cadastrados

class SessaoAnonima(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ip_address = db.Column(db.String(45), nullable=False)
    total_jogos = db.Column(db.Integer, default=0)
    ultimo_jogo = db.Column(db.DateTime, default=datetime.utcnow)

# Dados iniciais dos desafios
def criar_desafios_iniciais():
    desafios = [
        # Leve (50 desafios)
        {'categoria': 'Leve', 'descricao': 'Beije o pescoço do seu parceiro por 30 segundos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nas costas por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga 3 coisas que ama no corpo do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Abrace seu parceiro por 1 minuto', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho no cabelo do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as mãos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nos pés por 3 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga 5 elogios sensuais ao seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Acaricie o rosto do seu parceiro gentilmente', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os ombros do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nos braços por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga uma frase romântica no ouvido', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as costas do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho nas pernas do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga o que mais te excita no seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije o peito do seu parceiro suavemente', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem na barriga por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te faz sentir especial', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as costelas do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho no pescoço do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga uma fantasia que tem com seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as orelhas do seu parceiro suavemente', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nas têmporas por 1 minuto', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga o que mais admira na personalidade do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os dedos do seu parceiro um por um', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho nas costas das mãos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te faz rir', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije a testa do seu parceiro com carinho', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem no couro cabeludo por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga uma memória especial que tem com seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os pulsos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho nos braços do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga o que mais gosta de fazer com seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as costas das mãos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nos ombros por 3 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te deixa feliz', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije o queixo do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho no pescoço do seu parceiro por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga uma qualidade que ama no seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as bochechas do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nas costas por 4 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te inspira', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os cotovelos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho nas pernas do seu parceiro por 3 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga o que mais te atrai no seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os joelhos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem nos pés por 5 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te completa', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije os tornozelos do seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça carinho no rosto do seu parceiro por 2 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga uma promessa de amor ao seu parceiro', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Beije as costas do seu parceiro por 1 minuto', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Faça uma massagem completa nas mãos por 3 minutos', 'nivel': 'Leve'},
        {'categoria': 'Leve', 'descricao': 'Diga como seu parceiro te faz sentir amado(a)', 'nivel': 'Leve'},
        
        # Preliminares (50 desafios)
        {'categoria': 'Preliminares', 'descricao': 'Beije intensamente por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o corpo do seu parceiro por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga frases sensuais no ouvido do parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinhos íntimos por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o pescoço intensamente por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem nas coxas por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga frases picantes durante o beijo', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o peito do seu parceiro por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas partes íntimas por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga o que quer fazer com seu parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije a barriga do seu parceiro por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual nas costas por 4 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como seu parceiro te deixa louco(a)', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije as costas do seu parceiro por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas nádegas por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga uma fantasia que quer realizar', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o pescoço com mordidas leves por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem nas pernas por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como quer ser tocado(a) pelo parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o ombro do seu parceiro por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho no peito do seu parceiro por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga uma posição que quer experimentar', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije as costelas do seu parceiro por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem nos braços por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como seu parceiro te excita', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o peito com a língua por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas coxas por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga o que mais gosta no corpo do parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o pescoço com a língua por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual no peito por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga frases picantes enquanto beija o corpo', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije as costas com mordidas leves por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas partes íntimas por 4 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como quer ser beijado(a) pelo parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o peito intensamente por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual nas coxas por 4 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga uma fantasia que tem com seu parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o pescoço com carinho e mordidas por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas nádegas por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga o que mais te excita no seu parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o corpo todo por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual nas costas por 5 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga frases sensuais no ouvido por 1 minuto', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije as pernas do seu parceiro por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho no peito com a língua por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como seu parceiro te deixa louco(a) de desejo', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o pescoço com intensidade por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual nas pernas por 4 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga uma posição que quer experimentar com seu parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije as costas com carinho por 3 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça carinho nas partes íntimas por 5 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga o que mais gosta de fazer com seu parceiro', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Beije o peito com mordidas leves por 2 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Faça uma massagem sensual no corpo todo por 4 minutos', 'nivel': 'Médio'},
        {'categoria': 'Preliminares', 'descricao': 'Diga como quer ser tocado(a) pelo seu parceiro', 'nivel': 'Médio'},
        
        # Oral (20 desafios)
        {'categoria': 'Oral', 'descricao': 'Realize sexo oral por 5 minutos', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use técnicas variadas de sexo oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Combine sexo oral com carinhos', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Experimente diferentes posições para oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use brinquedos durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Realize sexo oral por 7 minutos com pausas', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use gelo durante o sexo oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Combine oral com massagem', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Experimente oral em posição 69', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use lubrificante durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Realize oral por 10 minutos com ritmo variado', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use vibrador durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Combine oral com beijos no corpo', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Experimente oral em posição sentada', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use gel durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Realize oral por 8 minutos com diferentes velocidades', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use estimulador durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Combine oral com carinho nas partes íntimas', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Experimente oral em posição deitada', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use óleo durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Realize oral por 6 minutos com pausas estratégicas', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use brinquedo anal durante o oral', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Combine oral com massagem nas costas', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Experimente oral em posição de joelhos', 'nivel': 'Alto'},
        {'categoria': 'Oral', 'descricao': 'Use creme durante o oral', 'nivel': 'Alto'},
        
        # Anal (15 desafios)
        {'categoria': 'Anal', 'descricao': 'Use lubrificante e estimule a região anal', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente penetração anal com muito cuidado', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use brinquedos anal com lubrificante', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Faça massagem anal com óleo', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente brinquedos de diferentes tamanhos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use gel anal e estimule por 5 minutos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente penetração anal com muito lubrificante', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use vibrador anal com lubrificante', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Faça massagem anal com óleo por 3 minutos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente plugs anal de diferentes tamanhos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use gel anal e estimule por 7 minutos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente penetração anal com muito cuidado e lubrificante', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use estimulador anal com lubrificante', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Faça massagem anal com óleo por 5 minutos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Experimente brinquedos anal progressivos', 'nivel': 'Extremo'},
        {'categoria': 'Anal', 'descricao': 'Use gel anal e estimule por 10 minutos', 'nivel': 'Extremo'},
        
        # Extremo (20 desafios)
        {'categoria': 'Extremo', 'descricao': 'Use amarras e brinquedos BDSM', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente roleplay com fantasias', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use vibradores e estimuladores', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente posições avançadas', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use gelo ou cera quente (com cuidado)', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use amarras e vendas nos olhos', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente roleplay de dominador/dominada', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use vibradores duplos simultaneamente', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente posições de suspensão', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use gelo e cera quente alternadamente', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use amarras e brinquedos de impacto', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente roleplay de médico/paciente', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use vibradores e estimuladores clitorianos', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente posições de inversão', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use gelo e óleo quente alternadamente', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use amarras e brinquedos de vibração', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente roleplay de professor/aluno', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use vibradores e estimuladores anais', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente posições de equilíbrio', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use gelo e creme quente alternadamente', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use amarras e brinquedos de estimulação', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente roleplay de policial/suspeito', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use vibradores e estimuladores múltiplos', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Experimente posições de flexibilidade', 'nivel': 'Extremo'},
        {'categoria': 'Extremo', 'descricao': 'Use gelo e óleo essencial quente', 'nivel': 'Extremo'},
    ]
    
    for desafio in desafios:
        if not Desafio.query.filter_by(descricao=desafio['descricao']).first():
            novo_desafio = Desafio(
                categoria=desafio['categoria'],
                descricao=desafio['descricao'],
                nivel=desafio['nivel']
            )
            db.session.add(novo_desafio)
    
    db.session.commit()

# Funções auxiliares
def get_client_ip():
    """Obtém o IP do cliente"""
    if request.headers.get('X-Forwarded-For'):
        return request.headers.get('X-Forwarded-For').split(',')[0]
    return request.remote_addr

def verificar_limite_jogos():
    """Verifica se o usuário anônimo pode jogar mais"""
    if 'user_id' in session:
        return True, "Usuário logado"
    
    ip = get_client_ip()
    sessao_anonima = SessaoAnonima.query.filter_by(ip_address=ip).first()
    
    if not sessao_anonima:
        return True, "Primeiro jogo"
    
    if sessao_anonima.total_jogos >= 3:
        return False, "Limite de 3 jogos atingido para usuários não cadastrados"
    
    return True, f"Jogos restantes: {3 - sessao_anonima.total_jogos}"

def registrar_jogo():
    """Registra um novo jogo"""
    if 'user_id' in session:
        usuario = Usuario.query.get(session['user_id'])
        if usuario:
            usuario.total_jogos += 1
            db.session.commit()
    else:
        ip = get_client_ip()
        sessao_anonima = SessaoAnonima.query.filter_by(ip_address=ip).first()
        
        if not sessao_anonima:
            sessao_anonima = SessaoAnonima(ip_address=ip, total_jogos=1)
            db.session.add(sessao_anonima)
        else:
            sessao_anonima.total_jogos += 1
            sessao_anonima.ultimo_jogo = datetime.utcnow()
    
    db.session.commit()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        usuario = Usuario.query.filter_by(username=username).first()
        
        if usuario and usuario.check_password(password):
            session['user_id'] = usuario.id
            session['username'] = usuario.username
            usuario.ultimo_login = datetime.utcnow()
            db.session.commit()
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Usuário ou senha incorretos!', 'error')
    
    return render_template('login.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validações
        if password != confirm_password:
            flash('As senhas não coincidem!', 'error')
            return render_template('cadastro.html')
        
        if Usuario.query.filter_by(username=username).first():
            flash('Nome de usuário já existe!', 'error')
            return render_template('cadastro.html')
        
        if Usuario.query.filter_by(email=email).first():
            flash('Email já cadastrado!', 'error')
            return render_template('cadastro.html')
        
        # Criar novo usuário
        novo_usuario = Usuario(username=username, email=email)
        novo_usuario.set_password(password)
        
        db.session.add(novo_usuario)
        db.session.commit()
        
        flash('Cadastro realizado com sucesso! Faça login para continuar.', 'success')
        return redirect(url_for('login'))
    
    return render_template('cadastro.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logout realizado com sucesso!', 'success')
    return redirect(url_for('home'))

@app.route('/categorias', methods=['GET', 'POST'])
def categorias():
    # Verificar limite de jogos
    pode_jogar, mensagem = verificar_limite_jogos()
    if not pode_jogar:
        flash(mensagem, 'error')
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        nome1 = request.form.get('nome1')
        nome2 = request.form.get('nome2')
        tipo_casal = request.form.get('tipo_casal')
        
        session['nome1'] = nome1
        session['nome2'] = nome2
        session['tipo_casal'] = tipo_casal
        
        return redirect(url_for('categorias'))
    
    # GET request - verificar se temos os dados necessários
    nome1 = session.get('nome1')
    nome2 = session.get('nome2')
    
    if not nome1 or not nome2:
        return redirect(url_for('home'))
    
    # Mostrar mensagem sobre limite de jogos se aplicável
    if not 'user_id' in session:
        flash(f"Usuário não cadastrado: {mensagem}", 'warning')
    
    return render_template('categorias.html', nome1=nome1, nome2=nome2)

@app.route('/jogo')
def jogo():
    nome1 = session.get('nome1')
    nome2 = session.get('nome2')
    categorias = session.get('categorias', [])
    
    print(f"Rota /jogo - Nome1: {nome1}, Nome2: {nome2}")
    print(f"Rota /jogo - Categorias da sessão: {categorias}")
    print(f"Rota /jogo - Tipo das categorias: {type(categorias)}")
    
    if not nome1 or not nome2:
        return redirect(url_for('home'))
    
    return render_template('jogo.html', nome1=nome1, nome2=nome2, categorias=categorias)

@app.route('/sortear_desafio', methods=['POST'])
def sortear_desafio():
    categorias = request.json.get('categorias', [])
    
    if not categorias:
        return jsonify({'erro': 'Nenhuma categoria selecionada'})
    
    # Buscar desafios das categorias selecionadas
    desafios = Desafio.query.filter(Desafio.categoria.in_(categorias)).all()
    
    if not desafios:
        return jsonify({'erro': 'Nenhum desafio encontrado para as categorias selecionadas'})
    
    # Sortear um desafio aleatório
    desafio_sorteado = random.choice(desafios)
    
    return jsonify({
        'categoria': desafio_sorteado.categoria,
        'descricao': desafio_sorteado.descricao,
        'nivel': desafio_sorteado.nivel
    })

@app.route('/salvar_categorias', methods=['POST'])
def salvar_categorias():
    categorias = request.json.get('categorias', [])
    print(f"Salvando categorias na sessão: {categorias}")
    session['categorias'] = categorias
    
    # Registrar o jogo
    registrar_jogo()
    
    print(f"Categorias salvas na sessão: {session.get('categorias', [])}")
    return jsonify({'sucesso': True})

@app.route('/config')
def config():
    return render_template('config.html')

@app.route('/adicionar_desafio', methods=['POST'])
def adicionar_desafio():
    data = request.json
    categoria = data.get('categoria')
    descricao = data.get('descricao')
    nivel = data.get('nivel')
    
    novo_desafio = Desafio(
        categoria=categoria,
        descricao=descricao,
        nivel=nivel
    )
    
    db.session.add(novo_desafio)
    db.session.commit()
    
    return jsonify({'sucesso': True})

@app.route('/obter_desafios')
def obter_desafios():
    desafios = Desafio.query.all()
    return jsonify([{
        'id': d.id,
        'categoria': d.categoria,
        'descricao': d.descricao,
        'nivel': d.nivel
    } for d in desafios])

@app.route('/remover_categoria_extremo', methods=['POST'])
def remover_categoria_extremo():
    """Remove todos os desafios da categoria 'Extremo' do banco de dados"""
    try:
        # Buscar todos os desafios da categoria 'Extremo'
        desafios_extremo = Desafio.query.filter_by(categoria='Extremo').all()
        
        print(f"Encontrados {len(desafios_extremo)} desafios da categoria 'Extremo'")
        
        # Remover cada desafio
        for desafio in desafios_extremo:
            print(f"Removendo desafio: {desafio.descricao}")
            db.session.delete(desafio)
        
        # Confirmar as mudanças
        db.session.commit()
        
        print(f"Removidos {len(desafios_extremo)} desafios da categoria 'Extremo'")
        
        return jsonify({
            'sucesso': True,
            'mensagem': f'Removidos {len(desafios_extremo)} desafios da categoria "Extremo"'
        })
        
    except Exception as e:
        print(f"Erro ao remover categoria 'Extremo': {e}")
        db.session.rollback()
        return jsonify({
            'sucesso': False,
            'erro': f'Erro ao remover categoria: {str(e)}'
        }), 500

if __name__ == '__main__':
    with app.app_context():
        # Criar tabelas
        db.create_all()
        
        # Inserir dados iniciais
        criar_desafios_iniciais()
    
    app.run(debug=True, host='0.0.0.0', port=5000) 