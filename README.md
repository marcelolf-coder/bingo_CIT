# 🎲 Bingo Online

Aplicação web em Python para bingo com múltiplos participantes.

## 🚀 Como executar

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute a aplicação:
```bash
python app.py
```

3. Acesse no navegador:
- Página inicial: http://localhost:5000
- Painel admin: http://localhost:5000/admin?key=admin123

## 📋 Funcionalidades

- ✅ Cadastro de participantes
- ✅ Geração de cartela única para cada participante (5x5)
- ✅ Painel administrativo para sortear números
- ✅ Atualização em tempo real dos números sorteados
- ✅ Marcação automática dos números na cartela

## 🔐 Segurança

⚠️ **Importante**: A senha do admin está hardcoded como "admin123". Em produção, implemente autenticação adequada!

## 📁 Estrutura

```
Bingo/
├── app.py                 # Aplicação Flask principal
├── requirements.txt       # Dependências
├── bingo.db              # Banco de dados SQLite (criado automaticamente)
└── templates/            # Templates HTML
    ├── base.html
    ├── index.html
    ├── cadastro.html
    ├── minha_cartela.html
    ├── admin.html
    └── admin_login.html
```

## 🎯 Como usar

1. **Participantes**: Acesse a página de cadastro, informe seu nome e gere sua cartela
2. **Administrador**: Acesse o painel admin e use o botão para sortear números
3. **Acompanhamento**: Os participantes veem seus números marcados automaticamente quando sorteados

