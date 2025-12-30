# ⚡ Início Rápido - Hospedagem Gratuita

## 🎯 Resumo: 3 Passos para Colocar no Ar

### 1️⃣ Preparar (5 minutos)
✅ **JÁ ESTÁ PRONTO!** Os arquivos necessários já foram criados:
- ✅ `Procfile`
- ✅ `requirements.txt` (com gunicorn)
- ✅ `runtime.txt`
- ✅ `.gitignore`
- ✅ Código ajustado para produção

### 2️⃣ GitHub (10 minutos)
1. Crie conta em: https://github.com
2. Crie repositório: "bingo-online"
3. Faça upload dos arquivos (via GitHub Desktop ou Git)

### 3️⃣ Render (5 minutos)
1. Acesse: https://render.com
2. Login com GitHub
3. New → Web Service
4. Conecte repositório
5. Configure:
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`
6. Deploy!

**Pronto!** Sua URL será: `https://bingo-online.onrender.com`

---

## 📋 Checklist Rápido

- [ ] Conta no GitHub criada
- [ ] Código enviado para GitHub
- [ ] Conta no Render criada
- [ ] Web Service criado
- [ ] Deploy concluído
- [ ] URL funcionando
- [ ] Senha do admin alterada (via variável de ambiente)

---

## 🔐 Segurança Rápida

No Render, adicione variáveis de ambiente:
- `SECRET_KEY`: (gere em https://randomkeygen.com/)
- `ADMIN_KEY`: (escolha uma senha forte)

---

## 📖 Documentação Completa

- **HOSPEDAGEM.md** - Guia completo com todas as opções
- **DEPLOY_RENDER.md** - Passo a passo detalhado do Render

---

## 💡 Dica

O plano gratuito do Render "dorme" após 15 min. Para manter ativo:
- Use UptimeRobot (gratuito) para fazer ping a cada 5 min
- Ou considere upgrade ($7/mês)

---

## ✅ Está Tudo Pronto!

Seu código já está configurado para produção. Só falta fazer o deploy! 🚀

