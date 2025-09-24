# 🚀 Instruções de Deploy

## Opções de Deploy

### 1. Heroku (Recomendado)

```bash
# Instalar Heroku CLI
# Fazer login
heroku login

# Criar app
heroku create seu-app-name

# Configurar variáveis de ambiente
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=sua_chave_secreta_muito_segura

# Deploy
git add .
git commit -m "Deploy inicial"
git push heroku main

# Abrir app
heroku open
```

### 2. Railway

1. Conecte seu repositório GitHub
2. Configure as variáveis de ambiente:
   - `FLASK_ENV=production`
   - `SECRET_KEY=sua_chave_secreta_muito_segura`
3. Deploy automático

### 3. Render

1. Conecte seu repositório GitHub
2. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn wsgi:app`
3. Configure variáveis de ambiente

### 4. VPS (DigitalOcean, AWS, etc.)

```bash
# Instalar dependências
sudo apt update
sudo apt install python3-pip nginx

# Clonar projeto
git clone seu-repositorio
cd app_casal

# Instalar dependências Python
pip3 install -r requirements.txt

# Configurar Nginx
sudo nano /etc/nginx/sites-available/app_casal

# Conteúdo do arquivo Nginx:
server {
    listen 80;
    server_name seu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

# Ativar site
sudo ln -s /etc/nginx/sites-available/app_casal /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# Rodar aplicação
gunicorn -w 4 -b 127.0.0.1:8000 wsgi:app
```

## Variáveis de Ambiente

Configure estas variáveis no seu servidor:

```bash
FLASK_ENV=production
SECRET_KEY=sua_chave_secreta_muito_segura_aqui
DATABASE_URL=sqlite:///couple_game.db
```

## Estrutura de Arquivos

```
app_casal/
├── app.py              # Aplicação principal
├── wsgi.py             # Entry point para servidores WSGI
├── config.py           # Configurações
├── requirements.txt    # Dependências Python
├── Procfile           # Para Heroku
├── runtime.txt        # Versão do Python
├── static/            # Arquivos estáticos
├── templates/         # Templates HTML
└── instance/          # Banco de dados (criado automaticamente)
```

## Segurança

1. **Mude a SECRET_KEY** para uma chave segura
2. **Use HTTPS** em produção
3. **Configure firewall** adequadamente
4. **Mantenha dependências atualizadas**

## Monitoramento

- Use serviços como Sentry para monitorar erros
- Configure logs adequadamente
- Monitore performance

## Backup

- Configure backup automático do banco de dados
- Use serviços como AWS S3 para backup de arquivos 