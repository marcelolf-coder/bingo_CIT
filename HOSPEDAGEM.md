# 🚀 Guia de Hospedagem Gratuita - Bingo Online

## 📋 Opções de Hospedagem Gratuita

### 1. **Render.com** (Recomendado - Mais Fácil) ⭐
- ✅ Plano gratuito disponível
- ✅ Deploy automático via GitHub
- ✅ HTTPS automático
- ✅ Fácil configuração

### 2. **Railway.app**
- ✅ Plano gratuito com $5 de crédito/mês
- ✅ Deploy simples
- ✅ HTTPS automático

### 3. **Fly.io**
- ✅ Plano gratuito generoso
- ✅ Deploy rápido
- ✅ Boa performance

### 4. **PythonAnywhere**
- ✅ Plano gratuito limitado
- ✅ Específico para Python
- ✅ Interface web simples

---

## 🎯 Opção 1: Render.com (Recomendado)

### Passo 1: Preparar o Código

1. Crie um arquivo `Procfile` na raiz do projeto:
```
web: gunicorn app:app
```

2. Atualize o `requirements.txt` para incluir gunicorn:
```
Flask==3.0.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

3. Ajuste o `app.py` para produção (já está no código)

### Passo 2: Criar Conta no GitHub

1. Acesse https://github.com
2. Crie uma conta (se não tiver)
3. Crie um novo repositório
4. Faça upload dos arquivos do projeto

### Passo 3: Deploy no Render

1. Acesse https://render.com
2. Crie uma conta (pode usar GitHub para login)
3. Clique em "New +" → "Web Service"
4. Conecte seu repositório GitHub
5. Configure:
   - **Name**: bingo-online (ou outro nome)
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free
6. Clique em "Create Web Service"
7. Aguarde o deploy (5-10 minutos)

### Passo 4: Configurar Variáveis de Ambiente

No painel do Render, vá em "Environment" e adicione:
- `PYTHON_VERSION`: 3.11

---

## 🎯 Opção 2: Railway.app

### Passo 1: Preparar o Código

Mesmo que Render (Procfile e requirements.txt)

### Passo 2: Deploy

1. Acesse https://railway.app
2. Crie conta com GitHub
3. Clique em "New Project"
4. Selecione "Deploy from GitHub repo"
5. Escolha seu repositório
6. Railway detecta automaticamente e faz o deploy
7. Clique em "Settings" → "Generate Domain" para obter URL pública

---

## 🎯 Opção 3: Fly.io

### Passo 1: Instalar Fly CLI

```bash
# Windows (PowerShell)
iwr https://fly.io/install.ps1 -useb | iex

# Ou baixe de: https://fly.io/docs/getting-started/installing-flyctl/
```

### Passo 2: Criar fly.toml

Crie um arquivo `fly.toml` na raiz:

```toml
app = "seu-app-bingo"
primary_region = "gru"  # São Paulo

[build]

[env]
  PORT = "8080"

[http_service]
  internal_port = 8080
  force_https = true
  auto_stop_machines = true
  auto_start_machines = true
  min_machines_running = 0
  processes = ["app"]

[[vm]]
  cpu_kind = "shared"
  cpus = 1
  memory_mb = 256
```

### Passo 3: Deploy

```bash
fly auth login
fly launch
fly deploy
```

---

## 🔒 Ajustes de Segurança para Produção

### 1. Alterar Secret Key

No `app.py`, altere:
```python
app.secret_key = os.environ.get('SECRET_KEY', 'sua-chave-super-secreta-aqui-mude-isso')
```

### 2. Alterar Senha do Admin

No `app.py`, altere todas as ocorrências de `'admin123'` para uma senha forte.

Ou use variável de ambiente:
```python
ADMIN_KEY = os.environ.get('ADMIN_KEY', 'sua-senha-forte-aqui')
```

### 3. Adicionar .gitignore

Crie `.gitignore`:
```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
bingo.db
.DS_Store
*.log
```

---

## 📝 Instruções Passo a Passo - Render.com (Mais Fácil)

### 1. Preparar Arquivos

Crie estes arquivos no projeto:

**Procfile** (sem extensão):
```
web: gunicorn app:app
```

**runtime.txt**:
```
python-3.11.0
```

### 2. Atualizar requirements.txt

```
Flask==3.0.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

### 3. Atualizar app.py (final do arquivo)

```python
if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

### 4. Criar Repositório GitHub

```bash
cd "c:\Users\marcelolf\Nova pasta\Bingo"
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/SEU-USUARIO/SEU-REPO.git
git push -u origin main
```

### 5. Deploy no Render

1. Acesse https://render.com
2. Sign up com GitHub
3. New → Web Service
4. Conecte repositório
5. Configure:
   - Name: bingo-online
   - Region: São Paulo (ou mais próximo)
   - Branch: main
   - Root Directory: (deixe vazio)
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Create Web Service
7. Aguarde deploy
8. Sua URL será: `https://bingo-online.onrender.com`

---

## 🌐 Acessar a Aplicação

Após o deploy, você terá uma URL como:
- Render: `https://seu-app.onrender.com`
- Railway: `https://seu-app.railway.app`
- Fly.io: `https://seu-app.fly.dev`

**URLs importantes:**
- Página inicial: `https://seu-app.onrender.com`
- Admin: `https://seu-app.onrender.com/admin?key=SUA_SENHA`

---

## ⚠️ Limitações do Plano Gratuito

### Render.com
- ⏱️ Aplicação "dorme" após 15 min de inatividade
- ⏱️ Primeira requisição após dormir pode demorar ~30s
- ✅ Ideal para uso intermitente

### Railway.app
- 💰 $5 de crédito grátis/mês
- ⚠️ Pode acabar rápido com muito tráfego

### Fly.io
- ✅ 3 VMs compartilhadas grátis
- ✅ Boa performance
- ✅ Não "dorme"

---

## 🔧 Troubleshooting

### Aplicação não inicia
- Verifique os logs no painel
- Confirme que `gunicorn` está no requirements.txt
- Verifique se o Procfile está correto

### Banco de dados não funciona
- Render recria o banco a cada deploy
- Considere usar banco externo (PostgreSQL gratuito no Render)

### Erro 500
- Verifique logs
- Confirme variáveis de ambiente
- Teste localmente primeiro

---

## 💡 Dica: Usar PostgreSQL (Opcional)

Para persistência de dados, use PostgreSQL gratuito no Render:

1. No Render: New → PostgreSQL
2. Copie a connection string
3. Atualize `app.py` para usar PostgreSQL ao invés de SQLite

---

## 📞 Suporte

- Render Docs: https://render.com/docs
- Railway Docs: https://docs.railway.app
- Fly.io Docs: https://fly.io/docs

