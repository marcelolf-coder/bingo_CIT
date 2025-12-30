# 🚀 Deploy Rápido no Render.com

## Passo a Passo Simplificado

### 1️⃣ Preparar o Código (JÁ FEITO ✅)
- ✅ Procfile criado
- ✅ requirements.txt atualizado
- ✅ runtime.txt criado
- ✅ .gitignore criado
- ✅ Código ajustado para produção

### 2️⃣ Criar Conta no GitHub

1. Acesse: https://github.com
2. Crie uma conta (ou faça login)
3. Clique em "New repository" (canto superior direito)
4. Nome: `bingo-online` (ou outro)
5. Marque "Public" ou "Private"
6. **NÃO** marque "Add README"
7. Clique em "Create repository"

### 3️⃣ Enviar Código para GitHub

**Opção A: Via GitHub Desktop (Mais Fácil)**
1. Baixe: https://desktop.github.com
2. Instale e faça login
3. File → Clone Repository → URL
4. Cole: `https://github.com/SEU-USUARIO/bingo-online.git`
5. Arraste os arquivos do projeto para a pasta
6. Commit: "Initial commit"
7. Push: "Push origin"

**Opção B: Via Git (Linha de Comando)**

Abra PowerShell na pasta do projeto:

```powershell
cd "c:\Users\marcelolf\Nova pasta\Bingo"

# Inicializar git
git init

# Adicionar arquivos
git add .

# Fazer commit
git commit -m "Initial commit - Bingo Online"

# Adicionar repositório remoto (SUBSTITUA SEU-USUARIO)
git remote add origin https://github.com/SEU-USUARIO/bingo-online.git

# Enviar para GitHub
git branch -M main
git push -u origin main
```

### 4️⃣ Deploy no Render

1. **Acesse**: https://render.com
2. **Clique em**: "Get Started for Free"
3. **Faça login com GitHub** (mais fácil)
4. **Autorize** o Render a acessar seus repositórios
5. **Clique em**: "New +" (canto superior direito)
6. **Selecione**: "Web Service"
7. **Conecte seu repositório**:
   - Se não aparecer, clique em "Configure account" e autorize
   - Selecione: `bingo-online` (ou o nome que você deu)
8. **Configure o serviço**:
   - **Name**: `bingo-online` (ou outro nome)
   - **Region**: `São Paulo` (ou mais próximo)
   - **Branch**: `main`
   - **Root Directory**: (deixe vazio)
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: `Free`
9. **Clique em**: "Create Web Service"
10. **Aguarde** o deploy (5-10 minutos)
    - Você verá os logs em tempo real
    - Quando aparecer "Your service is live", está pronto!

### 5️⃣ Configurar Variáveis de Ambiente (Opcional mas Recomendado)

No painel do Render:
1. Vá em **"Environment"**
2. Clique em **"Add Environment Variable"**
3. Adicione:
   - **Key**: `SECRET_KEY`
   - **Value**: (gere uma chave aleatória - pode usar: https://randomkeygen.com/)
   - **Key**: `ADMIN_KEY`
   - **Value**: (escolha uma senha forte para o admin)

### 6️⃣ Obter sua URL

Após o deploy, você terá uma URL como:
```
https://bingo-online.onrender.com
```

**URLs importantes:**
- Página inicial: `https://bingo-online.onrender.com`
- Admin: `https://bingo-online.onrender.com/admin?key=SUA_SENHA`

### 7️⃣ Compartilhar com Outros

Envie a URL para os participantes:
- Eles acessam: `https://bingo-online.onrender.com`
- Fazem cadastro
- Recebem suas cartelas
- Você acessa o admin para sortear números

---

## ⚠️ Importante

### Aplicação "Dorme" no Plano Gratuito
- Após 15 minutos sem uso, a aplicação "dorme"
- Primeira requisição após dormir pode demorar ~30 segundos
- Isso é normal no plano gratuito

### Para Evitar que Durma
- Use um serviço de "ping" automático (UptimeRobot - gratuito)
- Ou considere upgrade para plano pago ($7/mês)

---

## 🔧 Problemas Comuns

### Erro: "Module not found"
- Verifique se `gunicorn` está no `requirements.txt`
- Verifique os logs no Render

### Erro: "Application failed to respond"
- Verifique se o `Procfile` está correto
- Verifique se o `Start Command` está correto

### Banco de dados não persiste
- Render recria o banco a cada deploy
- Para persistência, use PostgreSQL (gratuito no Render)

---

## ✅ Checklist Final

- [ ] Código no GitHub
- [ ] Conta no Render criada
- [ ] Web Service criado e deployado
- [ ] URL funcionando
- [ ] Variáveis de ambiente configuradas
- [ ] Testado cadastro de participante
- [ ] Testado painel admin
- [ ] Senha do admin alterada

---

## 🎉 Pronto!

Sua aplicação está no ar! Compartilhe a URL com seus participantes.

